#!/usr/bin/env python3
"""Interactive Fresnel reflection and metal-detection project."""

from __future__ import annotations

import argparse
import cmath
import math
import tkinter as tk
from dataclasses import dataclass
from tkinter import messagebox, ttk

import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


EPSILON_0 = 8.8541878128e-12
THRESHOLD = 0.57
FREQUENCIES_GHZ = (1.0, 5.0, 10.0)


@dataclass(frozen=True)
class Material:
    name: str
    category: str
    color: str
    conductivity: float | None = None
    relative_permittivity: float | None = None

    @property
    def parameter(self) -> str:
        if self.conductivity is not None:
            return f"σ = {self.conductivity:.2e} S/m"
        return f"εᵣ = {self.relative_permittivity:g}"


MATERIALS = (
    Material("Cuivre", "Métal", "#ffb45c", conductivity=5.8e7),
    Material("Aluminium", "Métal", "#f27bc2", conductivity=3.5e7),
    Material("Acier simplifié", "Métal", "#70d6a5", conductivity=1.4e6),
    Material("Plastique", "Diélectrique", "#70a7ff", relative_permittivity=2.5),
    Material("Verre", "Diélectrique", "#54d6df", relative_permittivity=5.0),
)


def relative_permittivity(material: Material, frequency_ghz: float) -> complex:
    """Complex relative permittivity for the e^(jωt) convention."""
    if material.conductivity is None:
        assert material.relative_permittivity is not None
        return complex(material.relative_permittivity)
    omega = 2.0 * math.pi * frequency_ghz * 1e9
    return complex(1.0, -material.conductivity / (omega * EPSILON_0))


def fresnel(
    material: Material,
    frequency_ghz: float,
    angle_deg: float,
    polarization: str,
) -> tuple[complex, float]:
    """Return the complex Fresnel coefficient and energy reflectance."""
    if polarization not in ("TE", "TM"):
        raise ValueError("Polarization must be TE or TM.")
    if frequency_ghz <= 0 or not 0 <= angle_deg < 90:
        raise ValueError("Frequency must be positive and angle must be in [0, 90).")

    epsilon = relative_permittivity(material, frequency_ghz)
    cos_i = math.cos(math.radians(angle_deg))
    sin_i_squared = math.sin(math.radians(angle_deg)) ** 2
    # q = n₂ cos(θₜ); choosing the principal root gives the decaying
    # transmitted wave for passive materials under the e^(jωt) convention.
    q = cmath.sqrt(epsilon - sin_i_squared)

    if polarization == "TE":
        gamma = (cos_i - q) / (cos_i + q)
    else:
        gamma = (epsilon * cos_i - q) / (epsilon * cos_i + q)
    return gamma, abs(gamma) ** 2


def best_contrast(polarization: str) -> tuple[float, Material, Material, float]:
    """Find the largest metal/dielectric reflectance difference from 0° to 80°."""
    best: tuple[float, Material, Material, float] | None = None
    for angle in range(81):
        for metal in (m for m in MATERIALS if m.category == "Métal"):
            for dielectric in (m for m in MATERIALS if m.category == "Diélectrique"):
                metal_r = fresnel(metal, 5.0, angle, polarization)[1]
                dielectric_r = fresnel(dielectric, 5.0, angle, polarization)[1]
                candidate = (abs(metal_r - dielectric_r), metal, dielectric, float(angle))
                if best is None or candidate[0] > best[0]:
                    best = candidate
    assert best is not None
    return best


def detector_trials(
    material: Material,
    frequency_ghz: float,
    angle_deg: float,
    polarization: str,
    noise_percent: float,
    trials: int = 500,
) -> tuple[float, float, str, float]:
    """Return ideal R, one noisy reading, its class, and success percentage."""
    theoretical_r = fresnel(material, frequency_ghz, angle_deg, polarization)[1]
    standard_deviation = noise_percent / 100.0
    sample = float(np.clip(theoretical_r + np.random.normal(0, standard_deviation), 0, 1))
    measurements = np.clip(
        theoretical_r + np.random.normal(0, standard_deviation, size=trials),
        0,
        1,
    )
    correct = (measurements >= THRESHOLD) == (material.category == "Métal")
    classification = "Métal" if sample >= THRESHOLD else "Diélectrique"
    return theoretical_r, sample, classification, float(np.mean(correct) * 100.0)


def run_self_checks() -> None:
    """Quick, display-free checks for the model and detector."""
    for material in MATERIALS:
        te = fresnel(material, 5.0, 0.0, "TE")[1]
        tm = fresnel(material, 5.0, 0.0, "TM")[1]
        assert math.isclose(te, tm, rel_tol=1e-12)

    for material in (m for m in MATERIALS if m.category == "Métal"):
        for frequency in FREQUENCIES_GHZ:
            assert fresnel(material, frequency, 0, "TE")[1] > 0.99

    for material, expected_angle in (
        (next(m for m in MATERIALS if m.name == "Plastique"), 57.7),
        (next(m for m in MATERIALS if m.name == "Verre"), 65.9),
    ):
        measurements = [
            (fresnel(material, 5.0, angle / 10.0, "TM")[1], angle / 10.0)
            for angle in range(801)
        ]
        minimum_r, minimum_angle = min(measurements)
        assert abs(minimum_angle - expected_angle) < 0.2
        assert minimum_r < 1e-5

    np.random.seed(1234)
    for material in MATERIALS:
        _, _, _, accuracy = detector_trials(material, 5.0, 0.0, "TE", 0.0)
        assert accuracy == 100.0
    print("OK: Fresnel normal incidence, metal reflectance, Brewster angles, detector.")


class FresnelApp:
    """Tkinter desktop interface with the project studies and detector."""

    BG = "#0b1220"
    PANEL = "#111c30"
    RAISED = "#17243b"
    LINE = "#2a3952"
    TEXT = "#edf3ff"
    MUTED = "#a4b2c9"
    CYAN = "#54d6df"

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Détection des métaux · Coefficients de Fresnel")
        self.root.geometry("1220x850")
        self.root.minsize(940, 680)
        self.root.configure(bg=self.BG)
        self._configure_styles()
        self._build_header()
        self.tabs = ttk.Notebook(root)
        self.tabs.pack(fill="both", expand=True, padx=20, pady=(0, 18))
        self._build_model_tab()
        self._build_normal_tab()
        self._build_angle_tab()
        self._build_frequency_tab()
        self._build_detector_tab()
        self._build_analysis_tab()
        self._render_all()

    def _configure_styles(self) -> None:
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(".", font=("TkDefaultFont", 10))
        style.configure("TFrame", background=self.BG)
        style.configure("Panel.TFrame", background=self.PANEL)
        style.configure("TLabel", background=self.BG, foreground=self.TEXT)
        style.configure("Panel.TLabel", background=self.PANEL, foreground=self.TEXT)
        style.configure("Muted.TLabel", background=self.BG, foreground=self.MUTED)
        style.configure("PanelMuted.TLabel", background=self.PANEL, foreground=self.MUTED)
        style.configure(
            "TNotebook",
            background=self.BG,
            borderwidth=0,
            tabmargins=(2, 5, 2, 0),
        )
        style.configure(
            "TNotebook.Tab",
            background=self.RAISED,
            foreground=self.MUTED,
            padding=(13, 9),
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", self.PANEL)],
            foreground=[("selected", self.CYAN)],
        )
        style.configure(
            "Treeview",
            background=self.PANEL,
            fieldbackground=self.PANEL,
            foreground=self.TEXT,
            rowheight=30,
            borderwidth=0,
        )
        style.configure(
            "Treeview.Heading",
            background=self.RAISED,
            foreground=self.MUTED,
            padding=8,
            relief="flat",
        )
        style.map("Treeview", background=[("selected", "#24415a")])
        style.configure(
            "TButton",
            background=self.CYAN,
            foreground="#07131d",
            padding=(12, 8),
            borderwidth=0,
        )
        style.map("TButton", background=[("active", "#79e5e9")])
        style.configure(
            "TEntry",
            fieldbackground=self.RAISED,
            foreground=self.TEXT,
            insertcolor=self.TEXT,
            padding=6,
        )
        style.configure(
            "TCombobox",
            fieldbackground=self.RAISED,
            background=self.RAISED,
            foreground=self.TEXT,
            padding=5,
        )
        style.configure(
            "TScale",
            background=self.PANEL,
            troughcolor=self.RAISED,
        )

    def _build_header(self) -> None:
        header = tk.Frame(self.root, bg=self.BG)
        header.pack(fill="x", padx=25, pady=(20, 15))
        tk.Label(
            header,
            text="FRESNEL · MINI-PROJET N° 1",
            bg=self.BG,
            fg=self.CYAN,
            font=("TkDefaultFont", 10, "bold"),
        ).pack(anchor="w")
        tk.Label(
            header,
            text="Détection des métaux par réflexion",
            bg=self.BG,
            fg=self.TEXT,
            font=("TkDefaultFont", 23, "bold"),
        ).pack(anchor="w", pady=(3, 0))
        tk.Label(
            header,
            text="Simulation air–matériau · 1–10 GHz · 0–80° · polarisations TE et TM",
            bg=self.BG,
            fg=self.MUTED,
        ).pack(anchor="w", pady=(3, 0))

    def _new_tab(self, title: str) -> ttk.Frame:
        frame = ttk.Frame(self.tabs, padding=18)
        self.tabs.add(frame, text=title)
        return frame

    def _panel(self, parent: ttk.Frame, padding: int = 15) -> ttk.Frame:
        panel = ttk.Frame(parent, style="Panel.TFrame", padding=padding)
        return panel

    def _label(
        self,
        parent: tk.Misc,
        text: str,
        *,
        muted: bool = False,
        size: int = 10,
        bold: bool = False,
        wraplength: int = 0,
    ) -> tk.Label:
        return tk.Label(
            parent,
            text=text,
            justify="left",
            anchor="w",
            wraplength=wraplength or None,
            bg=self.PANEL if isinstance(parent, ttk.Frame) and parent.cget("style") == "Panel.TFrame" else self.BG,
            fg=self.MUTED if muted else self.TEXT,
            font=("TkDefaultFont", size, "bold" if bold else "normal"),
        )

    def _build_model_tab(self) -> None:
        tab = self._new_tab("Modèle")
        panel = self._panel(tab, 20)
        panel.pack(fill="both", expand=True)
        self._label(panel, "Coefficients de Fresnel", size=17, bold=True).pack(anchor="w")
        self._label(
            panel,
            "Interface plane entre l’air et un matériau homogène, isotrope et non magnétique (μᵣ = 1). "
            "Les métaux sont modélisés par une permittivité complexe avec la convention temporelle e^(jωt).",
            muted=True,
            wraplength=1000,
        ).pack(fill="x", pady=(7, 18))
        equations = (
            "Métaux : εᵣ(ω) = 1 − jσ/(ωε₀)",
            "q = n₂ cos(θₜ) = √(εᵣ − sin²(θᵢ))",
            "ΓTE = (cos θᵢ − q)/(cos θᵢ + q)",
            "ΓTM = (εᵣ cos θᵢ − q)/(εᵣ cos θᵢ + q)",
            "RTE,TM = |ΓTE,TM|²     ·     φ = arg(Γ)",
        )
        for equation in equations:
            line = tk.Label(
                panel,
                text=equation,
                anchor="w",
                bg="#0b1729",
                fg=self.CYAN,
                font=("TkFixedFont", 12),
                padx=13,
                pady=9,
            )
            line.pack(fill="x", pady=4)
        self._label(
            panel,
            "Matériaux : cuivre, aluminium et acier simplifié (conductivités indiquées dans le tableau) ; "
            "plastique εᵣ = 2,5 et verre εᵣ = 5, supposés sans pertes.",
            wraplength=1000,
        ).pack(fill="x", pady=(17, 8))
        self._label(
            panel,
            "Fiabilité : les calculs numériques sont directs, mais les prédictions supposent des surfaces "
            "lisses, une interface semi-infinie et des paramètres matériels constants. Rugosité, couches, "
            "pertes réelles, géométrie et calibration ne sont pas modélisées. L’acier est une approximation.",
            muted=True,
            wraplength=1000,
        ).pack(fill="x")

    def _make_tree(
        self,
        parent: ttk.Frame,
        columns: tuple[tuple[str, str, int], ...],
    ) -> ttk.Treeview:
        tree = ttk.Treeview(
            parent,
            columns=tuple(column[0] for column in columns),
            show="headings",
            height=8,
        )
        for key, title, width in columns:
            tree.heading(key, text=title)
            tree.column(key, width=width, minwidth=80, anchor="w")
        tree.pack(fill="x", expand=True)
        return tree

    def _build_normal_tab(self) -> None:
        tab = self._new_tab("Incidence normale")
        panel = self._panel(tab)
        panel.pack(fill="x", pady=(0, 12))
        self._label(panel, "Réflectance à incidence normale", size=15, bold=True).pack(anchor="w")
        self._label(
            panel,
            "TE et TM ont la même réflectance à 0°. Les valeurs sont calculées pour 1, 5 et 10 GHz.",
            muted=True,
        ).pack(anchor="w", pady=(4, 12))
        self.normal_tree = self._make_tree(
            panel,
            (
                ("material", "Matériau", 190),
                ("parameter", "Paramètre", 220),
                ("f1", "R à 1 GHz", 120),
                ("f5", "R à 5 GHz", 120),
                ("f10", "R à 10 GHz", 120),
                ("category", "Classe", 130),
            ),
        )
        note = self._panel(tab)
        note.pack(fill="x")
        self._label(
            note,
            "Les diélectriques sans pertes sont non dispersifs dans ce modèle. Les métaux réfléchissent "
            "presque toute la puissance ; leurs faibles écarts de réflectance exigent une mesure calibrée.",
            muted=True,
            wraplength=1000,
        ).pack(fill="x")

    def _build_angle_tab(self) -> None:
        tab = self._new_tab("Angle")
        self.angle_contrast_label = ttk.Label(tab, text="", style="Muted.TLabel")
        self.angle_contrast_label.pack(anchor="w", pady=(0, 8))
        container = ttk.Frame(tab)
        container.pack(fill="both", expand=True)
        self.angle_figure = Figure(figsize=(10, 4.8), dpi=100, facecolor=self.PANEL)
        self.angle_axes = (
            self.angle_figure.add_subplot(1, 2, 1),
            self.angle_figure.add_subplot(1, 2, 2),
        )
        self._style_axes(self.angle_axes)
        self.angle_canvas = FigureCanvasTkAgg(self.angle_figure, master=container)
        self.angle_canvas.get_tk_widget().pack(fill="both", expand=True)
        self._plot_angles()

    def _build_frequency_tab(self) -> None:
        tab = self._new_tab("Fréquence")
        self._label(
            tab,
            "Incidence normale : réflectance et phase du coefficient complexe sur 1–10 GHz.",
            muted=True,
        ).pack(anchor="w", pady=(0, 8))
        container = ttk.Frame(tab)
        container.pack(fill="both", expand=True)
        self.frequency_figure = Figure(figsize=(10, 4.8), dpi=100, facecolor=self.PANEL)
        self.frequency_axes = (
            self.frequency_figure.add_subplot(1, 2, 1),
            self.frequency_figure.add_subplot(1, 2, 2),
        )
        self._style_axes(self.frequency_axes)
        self.frequency_canvas = FigureCanvasTkAgg(self.frequency_figure, master=container)
        self.frequency_canvas.get_tk_widget().pack(fill="both", expand=True)
        self._plot_frequency()

    def _style_axes(self, axes: tuple) -> None:
        for axis in axes:
            axis.set_facecolor(self.PANEL)
            axis.tick_params(colors=self.MUTED, labelsize=8)
            for spine in axis.spines.values():
                spine.set_color(self.LINE)
            axis.grid(color=self.LINE, linewidth=0.65, alpha=0.75)
            axis.title.set_color(self.TEXT)
            axis.xaxis.label.set_color(self.MUTED)
            axis.yaxis.label.set_color(self.MUTED)

    def _plot_angles(self) -> None:
        angles = np.linspace(0.0, 80.0, 321)
        for axis, polarization in zip(self.angle_axes, ("TE", "TM")):
            axis.clear()
            self._style_axes((axis,))
            for material in MATERIALS:
                reflectances = [
                    100.0 * fresnel(material, 5.0, float(angle), polarization)[1]
                    for angle in angles
                ]
                axis.plot(angles, reflectances, color=material.color, label=material.name, linewidth=1.8)
            axis.set_title(f"Réflectance {polarization} · 5 GHz", fontsize=10)
            axis.set_xlabel("Angle d’incidence (°)")
            axis.set_ylabel("R (%)")
            axis.set_xlim(0, 80)
            axis.set_ylim(0, 100)
            axis.legend(
                fontsize=7,
                facecolor=self.PANEL,
                edgecolor=self.LINE,
                labelcolor=self.TEXT,
                loc="best",
            )
        self.angle_figure.tight_layout(pad=2)
        self.angle_canvas.draw_idle()
        te = best_contrast("TE")
        tm = best_contrast("TM")
        self.angle_contrast_label.configure(
            text=(
                f"Contraste maximal sur 0–80° : TE {te[1].name} / {te[2].name} à {te[3]:.0f}° "
                f"({te[0] * 100:.2f} points) · TM {tm[1].name} / {tm[2].name} à {tm[3]:.0f}° "
                f"({tm[0] * 100:.2f} points). Brewster TM : plastique ≈ 58°, verre ≈ 66°."
            )
        )

    def _plot_frequency(self) -> None:
        frequencies = np.linspace(1.0, 10.0, 181)
        reflectance_axis, phase_axis = self.frequency_axes
        reflectance_axis.clear()
        phase_axis.clear()
        self._style_axes(self.frequency_axes)
        for material in MATERIALS:
            coefficients = [fresnel(material, float(f), 0.0, "TE")[0] for f in frequencies]
            reflectances = [abs(coefficient) ** 2 * 100 for coefficient in coefficients]
            phases = [math.degrees(cmath.phase(coefficient)) for coefficient in coefficients]
            reflectance_axis.plot(
                frequencies, reflectances, color=material.color, label=material.name, linewidth=1.8
            )
            phase_axis.plot(
                frequencies, phases, color=material.color, label=material.name, linewidth=1.8
            )
        reflectance_axis.set_title("Réflectance R(f)", fontsize=10)
        reflectance_axis.set_xlabel("Fréquence (GHz)")
        reflectance_axis.set_ylabel("R (%)")
        reflectance_axis.set_xlim(1, 10)
        reflectance_axis.set_ylim(0, 100)
        phase_axis.set_title("Phase φ(f) · TE", fontsize=10)
        phase_axis.set_xlabel("Fréquence (GHz)")
        phase_axis.set_ylabel("Phase (°)")
        phase_axis.set_xlim(1, 10)
        phase_axis.set_ylim(-180, 180)
        for axis in self.frequency_axes:
            axis.legend(
                fontsize=7,
                facecolor=self.PANEL,
                edgecolor=self.LINE,
                labelcolor=self.TEXT,
                loc="best",
            )
        self.frequency_figure.tight_layout(pad=2)
        self.frequency_canvas.draw_idle()

    def _build_detector_tab(self) -> None:
        tab = self._new_tab("Détecteur")
        controls = self._panel(tab)
        controls.pack(fill="x", pady=(0, 12))
        self.frequency_var = tk.StringVar(value="5")
        self.angle_var = tk.DoubleVar(value=0)
        self.polarization_var = tk.StringVar(value="TE")
        self.noise_var = tk.StringVar(value="2")

        row = ttk.Frame(controls, style="Panel.TFrame")
        row.pack(fill="x")
        self._input(row, "Fréquence (GHz)", self.frequency_var, width=10).pack(side="left", padx=(0, 12))
        angle_box = ttk.Frame(row, style="Panel.TFrame")
        angle_box.pack(side="left", padx=(0, 12))
        self._label(angle_box, "Angle (°)", muted=True).pack(anchor="w")
        self.angle_value_label = ttk.Label(angle_box, text="0°", style="Panel.TLabel")
        self.angle_value_label.pack(anchor="w")
        ttk.Scale(
            angle_box,
            from_=0,
            to=80,
            variable=self.angle_var,
            command=self._angle_changed,
            length=170,
        ).pack()
        polarization_box = ttk.Frame(row, style="Panel.TFrame")
        polarization_box.pack(side="left", padx=(0, 12))
        self._label(polarization_box, "Polarisation", muted=True).pack(anchor="w")
        ttk.Combobox(
            polarization_box,
            textvariable=self.polarization_var,
            values=("TE", "TM"),
            state="readonly",
            width=8,
        ).pack(pady=(5, 0))
        self._input(row, "Bruit σ (points de R, %)", self.noise_var, width=12).pack(
            side="left", padx=(0, 12)
        )
        ttk.Button(row, text="Simuler 500 mesures", command=self._run_detector).pack(side="left", pady=(18, 0))

        self._label(
            controls,
            "Seuil fixe : R = 57 % (au-dessus : métal). Seuil choisi à mi-distance entre "
            "le verre (14,6 %) et l’acier (99,8 %) à incidence normale.",
            muted=True,
            wraplength=1050,
        ).pack(anchor="w", pady=(15, 0))
        results = self._panel(tab)
        results.pack(fill="x")
        self.detector_tree = self._make_tree(
            results,
            (
                ("material", "Matériau", 170),
                ("ideal", "R théorique", 130),
                ("sample", "Mesure bruitée", 145),
                ("class", "Décision", 140),
                ("accuracy", "Succès sur 500 essais", 190),
            ),
        )
        self.detector_status = ttk.Label(tab, text="", style="Muted.TLabel")
        self.detector_status.pack(anchor="w", pady=(9, 0))
        self._label(
            tab,
            "Le bruit est gaussien, indépendant, ajouté à R en points de pourcentage et borné entre 0 et 100 %. "
            "Les résultats dépendent aussi de l’angle, du matériau et de la calibration.",
            muted=True,
            wraplength=1050,
        ).pack(anchor="w", pady=(8, 0))

    def _input(
        self,
        parent: ttk.Frame,
        label: str,
        variable: tk.StringVar,
        *,
        width: int,
    ) -> ttk.Frame:
        box = ttk.Frame(parent, style="Panel.TFrame")
        self._label(box, label, muted=True).pack(anchor="w")
        ttk.Entry(box, textvariable=variable, width=width).pack(anchor="w", pady=(5, 0))
        return box

    def _angle_changed(self, value: str) -> None:
        angle = round(float(value))
        self.angle_var.set(angle)
        self.angle_value_label.configure(text=f"{angle}°")

    def _run_detector(self) -> None:
        try:
            frequency = float(self.frequency_var.get())
            noise = float(self.noise_var.get())
            angle = float(self.angle_var.get())
            polarization = self.polarization_var.get()
            if not math.isfinite(frequency) or not 1 <= frequency <= 10:
                raise ValueError("La fréquence doit être comprise entre 1 et 10 GHz.")
            if not math.isfinite(noise) or not 0 <= noise <= 30:
                raise ValueError("Le bruit doit être compris entre 0 et 30 points de R.")
        except ValueError as error:
            messagebox.showerror("Paramètres invalides", str(error), parent=self.root)
            return

        for item in self.detector_tree.get_children():
            self.detector_tree.delete(item)
        for material in MATERIALS:
            theoretical, sample, classification, accuracy = detector_trials(
                material, frequency, angle, polarization, noise
            )
            expected = material.category
            self.detector_tree.insert(
                "",
                "end",
                values=(
                    material.name,
                    f"{theoretical * 100:.3f} %",
                    f"{sample * 100:.2f} %",
                    classification,
                    f"{accuracy:.1f} %",
                ),
                tags=("correct" if classification == expected else "incorrect",),
            )
        self.detector_tree.tag_configure("correct", foreground="#70d6a5")
        self.detector_tree.tag_configure("incorrect", foreground="#ff8383")
        self.detector_status.configure(
            text=(
                f"500 essais par matériau · {polarization} · {frequency:.1f} GHz · "
                f"{angle:.0f}° · bruit σ = {noise:.1f} point(s) de R"
            )
        )

    def _build_analysis_tab(self) -> None:
        tab = self._new_tab("Analyse")
        canvas = tk.Canvas(tab, bg=self.BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=canvas.yview)
        content = ttk.Frame(canvas, style="TFrame")
        content.bind(
            "<Configure>",
            lambda _event: canvas.configure(scrollregion=canvas.bbox("all")),
        )
        canvas.create_window((0, 0), window=content, anchor="nw", tags="content")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        canvas.bind("<Configure>", lambda event: canvas.itemconfigure("content", width=event.width))

        discussions = (
            (
                "La réflexion distingue-t-elle toujours métal et diélectrique ?",
                "Non. Dans le modèle idéal, les classes sont séparées aux fréquences étudiées. En pratique, "
                "l’angle rasant, la rugosité, les couches de peinture ou d’oxyde, les pertes diélectriques "
                "et la géométrie peuvent faire se recouvrir les réponses.",
            ),
            (
                "Pourquoi les réponses des métaux sont-elles proches ?",
                "Dans cette bande, σ est très grande devant ωε₀. L’impédance du métal est très inférieure "
                "à celle de l’air, Γ tend vers une réflexion de module 1 et R tend vers 100 %. "
                "Les variations de conductivité n’apportent que de faibles écarts de module et de phase.",
            ),
            (
                "Amplitude, phase ou combinaison ?",
                "L’amplitude est simple et très efficace pour le tri idéal métal/diélectrique. La phase "
                "est sensible à l’impédance complexe et peut aider à séparer des matériaux proches. "
                "Une combinaison amplitude–phase sur plusieurs fréquences et angles est plus informative, "
                "mais demande une calibration de phase.",
            ),
            (
                "Quelles limites pour un objet réel ?",
                "Le modèle ignore les arêtes, la courbure, la taille finie, la diffraction, la polarisation "
                "croisée, les couches, la rugosité et le couplage de l’antenne. σ seule ne caractérise pas "
                "l’alliage, sa température ou son état de surface. Une validation expérimentale reste nécessaire.",
            ),
            (
                "Peut-on identifier le métal exact ?",
                "Une seule mesure de réflectance énergétique ne suffit généralement pas : cuivre, aluminium "
                "et acier réfléchissent presque toute la puissance. Une mesure complexe calibrée, large bande "
                "et répétée à plusieurs angles pourrait mieux estimer l’impédance, sans éliminer les incertitudes.",
            ),
        )
        for question, answer in discussions:
            panel = self._panel(content, 14)
            panel.pack(fill="x", pady=(0, 10))
            self._label(panel, question, size=11, bold=True).pack(anchor="w")
            self._label(panel, answer, muted=True, wraplength=1000).pack(fill="x", pady=(7, 0))

    def _render_all(self) -> None:
        for material in MATERIALS:
            values = [fresnel(material, f, 0, "TE")[1] * 100 for f in FREQUENCIES_GHZ]
            self.normal_tree.insert(
                "",
                "end",
                values=(
                    material.name,
                    material.parameter,
                    *(f"{value:.3f} %" for value in values),
                    material.category,
                ),
            )
        self._run_detector()


def main() -> None:
    parser = argparse.ArgumentParser(description="Simulation Fresnel et détecteur métal/diélectrique.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Vérifie les calculs sans ouvrir l’interface graphique.",
    )
    args = parser.parse_args()
    if args.check:
        run_self_checks()
        return

    root = tk.Tk()
    FresnelApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
