import customtkinter as ctk
import cv2
from PIL import Image, ImageTk
import threading
import queue
import time
from typing import Optional

# Configuración estética global
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class HelpWindow(ctk.CTkToplevel):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.title("Guía de Controles — VisionSurf")
        self.geometry("450x580")
        self.resizable(False, False)
        self.after(200, lambda: self.focus_force()) # Asegurar que aparezca al frente
        
        self.grid_columnconfigure(0, weight=1)
        
        # Header
        ctk.CTkLabel(self, text="¿CÓMO JUGAR?", font=("Outfit Bold", 24), text_color="#3b8ed0").pack(pady=(30, 10))
        
        # Section: Movimientos
        self._create_section("🏃 MOVIMIENTOS FÍSICOS", [
            ("Saltar", "Salta físicamente o levanta los brazos rápido."),
            ("Agacharse", "Haz una sentadilla rápida (squat)."),
            ("Lados", "Inclina tu torso hacia la izquierda o derecha.")
        ])
        
        # Section: Teclas (Basado en settings.py default)
        self._create_section("⌨️ TECLAS SIMULADAS", [
            ("Salto", "Flecha Arriba (↑)"),
            ("Agacharse", "Flecha Abajo (↓)"),
            ("Giro", "Flechas Izquierda/Derecha (←→)")
        ])
        
        # Section: Emergencia
        self._create_section("🚨 SEGURIDAD (FAILSAFE)", [
            ("Abortar", "Mueve el mouse a la ESQUINA SUPERIOR IZQUIERDA\nde tu pantalla para detener el programa.")
        ], color="#e67c73")
        
        # Botón Cerrar
        ctk.CTkButton(self, text="Entendido", command=self.destroy, fg_color="#333", height=40).pack(pady=30)

    def _create_section(self, title, items, color="#3b8ed0"):
        frame = ctk.CTkFrame(self, fg_color="transparent")
        frame.pack(fill="x", padx=40, pady=10)
        
        ctk.CTkLabel(frame, text=title, font=("Outfit Bold", 14), text_color=color).pack(anchor="w")
        
        for item, desc in items:
            row = ctk.CTkFrame(frame, fg_color="transparent")
            row.pack(fill="x", pady=2)
            ctk.CTkLabel(row, text=f"• {item}:", font=("Outfit Bold", 12), text_color="#888").pack(side="left")
            ctk.CTkLabel(row, text=f" {desc}", font=("Outfit", 12)).pack(side="left")

class Dashboard:
    def __init__(self, calibrator):
        self._help_window = None
        self._calib = calibrator
        self._root = ctk.CTk()
        self._root.title("VisionSurf — Motion Control Dashboard")
        self._root.geometry("1100x650")
        
        # Colas de comunicación
        self.frame_queue = queue.Queue(maxsize=1)
        self.stats_queue = queue.Queue(maxsize=1)
        
        self._running = True
        self._setup_ui()
        
        # Iniciar loop de actualización de UI
        self._update_loop()

    def _setup_ui(self):
        # ─── Grid Configuration ──────────────────────────────
        self._root.grid_columnconfigure(0, weight=3) # Video
        self._root.grid_columnconfigure(1, weight=1) # Stats
        self._root.grid_rowconfigure(0, weight=1)
        
        # ─── Panel Izquierdo: Video ──────────────────────────
        self.video_frame = ctk.CTkFrame(self._root, corner_radius=15, fg_color="#1a1a1a")
        self.video_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        
        self.video_label = ctk.CTkLabel(self.video_frame, text="Iniciando Cámara...", font=("Outfit", 20))
        self.video_label.pack(expand=True, fill="both", padx=10, pady=10)
        
        # ─── Panel Derecho: Stats ────────────────────────────
        self.stats_panel = ctk.CTkFrame(self._root, corner_radius=15, fg_color="#242424")
        self.stats_panel.grid(row=0, column=1, padx=(0, 20), pady=20, sticky="nsew")
        
        # Título Sección
        self.title_label = ctk.CTkLabel(self.stats_panel, text="ESTADO EN VIVO", font=("Outfit Bold", 22), text_color="#3b8ed0")
        self.title_label.pack(pady=(20, 10))
        
        # Acción Actual (Grande)
        self.action_display = ctk.CTkLabel(self.stats_panel, text="NONE", font=("Outfit Bold", 48), text_color="white")
        self.action_display.pack(pady=10)
        
        # Divider
        ctk.CTkFrame(self.stats_panel, height=2, fg_color="#333").pack(fill="x", padx=20, pady=10)
        
        # Métricas
        self.fps_label = self._create_stat_row("FPS", "0.0")
        self.conf_label = self._create_stat_row("Confianza", "0%")
        
        # Barra de Calibración
        self.calib_label = ctk.CTkLabel(self.stats_panel, text="Calibración", font=("Outfit", 14), text_color="#888")
        self.calib_label.pack(pady=(20, 0), anchor="w", padx=30)
        
        self.calib_bar = ctk.CTkProgressBar(self.stats_panel, orientation="horizontal", height=15)
        self.calib_bar.pack(fill="x", padx=30, pady=(5, 10))
        self.calib_bar.set(0)
        
        # ─── Panel Inferior: Botones ─────────────────────────
        self.button_frame = ctk.CTkFrame(self.stats_panel, fg_color="transparent")
        self.button_frame.pack(side="bottom", fill="x", pady=20)
        
        self.btn_recalib = ctk.CTkButton(self.button_frame, text="Recalibrar", command=self._on_recalibrate, 
                                        fg_color="#3b8ed0", hover_color="#2b6ea0", height=40)
        self.btn_recalib.pack(padx=20, pady=5, fill="x")
        
        self.btn_help = ctk.CTkButton(self.button_frame, text="Ayuda / Controles", command=self._on_help, 
                                     fg_color="#333", hover_color="#444", height=40)
        self.btn_help.pack(padx=20, pady=5, fill="x")

    def _create_stat_row(self, label_text, value_init):
        row = ctk.CTkFrame(self.stats_panel, fg_color="transparent")
        row.pack(fill="x", padx=30, pady=5)
        
        lbl = ctk.CTkLabel(row, text=label_text, font=("Outfit", 16), text_color="#aaa")
        lbl.pack(side="left")
        
        val = ctk.CTkLabel(row, text=value_init, font=("Outfit Bold", 18), text_color="white")
        val.pack(side="right")
        return val

    def _on_recalibrate(self):
        print("[UI] Solicitando recalibración...")
        self._calib.start()

    def _on_help(self):
        if self._help_window is None or not self._help_window.winfo_exists():
            self._help_window = HelpWindow(self._root)
        else:
            self._help_window.focus_force()

    def _update_loop(self):
        if not self._running:
            return
            
        # 1. Actualizar Video
        try:
            frame_bgr = self.frame_queue.get_nowait()
            # Convertir BGR a RGB para PIL
            frame_rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame_rgb)
            
            # Ajustar tamaño al contenedor manteniendo aspect ratio (opcional)
            # Por ahora fixed size o responsive simple
            ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=(720, 540))
            self.video_label.configure(image=ctk_img, text="")
        except queue.Empty:
            pass

        # 2. Actualizar Stats
        try:
            stats = self.stats_queue.get_nowait()
            # stats = { "action": str, "fps": float, "confidence": float, "calib_progress": float }
            
            self.action_display.configure(text=stats["action"])
            self.fps_label.configure(text=f"{stats['fps']:.1f}")
            self.conf_label.configure(text=f"{int(stats['confidence']*100)}%")
            self.calib_bar.set(stats["calib_progress"])
            
            # Cambiar color de la acción para mayor feedback
            colors = {"JUMP": "#57bb8a", "DUCK": "#e67c73", "LEFT": "#4285f4", "RIGHT": "#f4b400", "NONE": "white"}
            self.action_display.configure(text_color=colors.get(stats["action"], "white"))
            
        except queue.Empty:
            pass

        self._root.after(10, self._update_loop)

    def update_data(self, image, action, fps, confidence, calib_progress):
        """Enviado desde el hilo de procesamiento"""
        try:
            self.frame_queue.put_nowait(image)
            self.stats_queue.put_nowait({
                "action": action,
                "fps": fps,
                "confidence": confidence,
                "calib_progress": calib_progress
            })
        except queue.Full:
            pass

    def mainloop(self):
        self._root.mainloop()

    def is_open(self) -> bool:
        return self._running

    def destroy(self):
        self._running = False
        self._root.quit()
        self._root.destroy()
