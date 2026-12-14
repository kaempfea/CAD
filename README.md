# CAD – Parametrische 3D-Druck-Modelle

Sammlung parametrischer, **100 % stützfrei (support-free)** druckbarer FDM-Modelle, erstellt in Python mit [`build123d`](https://github.com/gumyr/build123d).  
Jedes Projekt enthält neben dem parametrischen Python-Skript direkt druckfertige **STL**-Dateien, **STEP**-Dateien zur Weiterbearbeitung im CAD sowie technische **SVG**- und Vorschau-Ansichten.

## Übersicht

| Modell | Maße (B × T × H) | Druckbett | Stützen | Dateien |
| :--- | :--- | :--- | :--- | :--- |
| [Kühlschrank-Getränkestapler](#1-kühlschrank-getränkestapler-fridge_drink_stacker) | `219,0 × 178,0 × 27,9 mm` | ≥ 220 × 220 mm | Keine | [Ordner](fridge_drink_stacker/) |
| [Modulares 3-Stufen-Gewürzregal](#2-modulares-3-stufen-gewürzregal-modular_spice_rack) | `154,5 × 164,0 × 68,0 mm` *(pro Modul)* | ≥ 180 × 180 mm | Keine | [Ordner](modular_spice_rack/) |
| [Müller-Milch-Schreibtischhalter](#3-müller-milch-schreibtischhalter-muellermilch_holder) | `Ø 108,0 × 96,0 mm` | ≥ 120 × 120 mm | Keine | [Ordner](muellermilch_holder/) |

---

## 1. Kühlschrank-Getränkestapler (`fridge_drink_stacker`)

Ein geschwungener 3-fach-Flaschen- und Dosenstapler für den Kühlschrank mit tiefen, G1-tangentialen Wellenmulden („Kuhlen“) zum Pyramiden-Stapeln.

![Kühlschrank-Getränkestapler Ansichten](fridge_drink_stacker/fridge_drink_stacker_views.png)

<details>
<summary>Schnittansicht anzeigen</summary>

![Kühlschrank-Getränkestapler Schnittansicht](fridge_drink_stacker/fridge_drink_stacker_section_views.png)

</details>

**Highlights:**
- **Universelle Passform:** 3 runde Mulden (`R = 38 mm` / `Ø 76 mm`, Achsabstand `75 mm`, Innenlänge `170 mm`) – passend für 0,33 L & 0,5 L Dosen (`Ø 66 mm`) sowie 0,4–0,5 L Flaschen bis `Ø 75 mm` (inkl. Müller Milch).
- **Weiche Konturen:** Abgerundete Außenkanten (`R = 12 mm`) und gewellte vordere/hintere Stopplippen verhindern ein Herausrutschen.
- **Belüftung & Drainage:** 6 Langlöcher im Boden für Luftzirkulation und Kondenswasser-Ablauf.
- **Stützfrei druckbar:** Komplett ohne Überhänge konstruiert; passt auf 220 × 220 mm Druckbetten.

**Enthaltene Dateien:**
- [`fridge_drink_stacker.py`](fridge_drink_stacker/fridge_drink_stacker.py) – Parametrisches `build123d`-Skript
- [`fridge_drink_stacker.stl`](fridge_drink_stacker/fridge_drink_stacker.stl) – Druckfertiges STL-Modell
- [`fridge_drink_stacker.step`](fridge_drink_stacker/fridge_drink_stacker.step) – STEP-Volumenmodell
- [`fridge_drink_stacker.svg`](fridge_drink_stacker/fridge_drink_stacker.svg) – 2D-Ansicht

---

## 2. Modulares 3-Stufen-Gewürzregal (`modular_spice_rack`)

Ein seitlich beliebig erweiterbares 3-Stufen-Gewürzregal mit vertikalen Schwalbenschwanz-Steckverbindungen und bündigen Abschlusskappen – kompakt genug selbst für kleine Druckbetten (z. B. Bambu Lab A1 mini mit `180 × 180 mm`).

![Modulares Gewürzregal Ansichten](modular_spice_rack/spice_rack_module_views.png)

<details>
<summary>Schnittansicht (45°-Gewölbebögen) anzeigen</summary>

![Modulares Gewürzregal Schnittansicht](modular_spice_rack/spice_rack_module_section_views.png)

</details>

**Highlights:**
- **Endlos erweiterbar:** Doppelte vertikale Schwalbenschwanzverbindungen (`0,25 mm` FDM-Spiel) verbinden beliebig viele Module ohne Schrauben, Kleber oder Clips.
- **3 übersichtliche Stufen:** Stufenhöhen `6 / 34 / 62 mm` (`28 mm` Sprung), ca. `54,5–55 mm` Tiefe je Stufe (ca. 3 Gläser à `Ø 45–48 mm` pro Stufe) mit abgesenkten Frontlippen für freie Sicht auf Etiketten und `0,6 mm` Anti-Rutsch-Rillen.
- **Leicht & stabil:** Selbsttragende `45°`-Gewölbebögen unter Stufe 2 und 3 sparen Material und drucken komplett ohne Stützstruktur.
- **Sauberer Abschluss:** Passende linke und rechte Abschlusskappen (`45°`-Außenfase) decken die äußeren Schwalbenschwanz-Profile bündig ab.
- **Kollisionsgeprüft:** Das Skript verifiziert beim Ausführen per OpenCASCADE, dass die komplette 4-teilige Baugruppe (`0,0 mm³` Überschneidung) sauber ineinander passt.

**Enthaltene Dateien:**
- [`modular_spice_rack.py`](modular_spice_rack/modular_spice_rack.py) – Parametrisches `build123d`-Skript (erzeugt Modul, beide Endkappen und Baugruppe)
- [`spice_rack_module.stl`](modular_spice_rack/spice_rack_module.stl) / [`.step`](modular_spice_rack/spice_rack_module.step) / [`.svg`](modular_spice_rack/spice_rack_module.svg) – Basismodul
- [`spice_rack_endcap_left.stl`](modular_spice_rack/spice_rack_endcap_left.stl) / [`.step`](modular_spice_rack/spice_rack_endcap_left.step) – Linke Endkappe
- [`spice_rack_endcap_right.stl`](modular_spice_rack/spice_rack_endcap_right.stl) / [`.step`](modular_spice_rack/spice_rack_endcap_right.step) – Rechte Endkappe
- [`spice_rack_2x_assembly.step`](modular_spice_rack/spice_rack_2x_assembly.step) – Komplette 4-teilige Baugruppe (Endkappe links + 2 Module + Endkappe rechts)

---

## 3. Müller-Milch-Schreibtischhalter (`muellermilch_holder`)

Ein kippsicherer Schreibtischhalter für 400 ml Müller-Milch-PET-Flaschen (`Ø 74 mm`) mit Griffrippen, Etiketten-Ausschnitt und optionalen Blumen-Cutouts.

![Müller-Milch-Schreibtischhalter Ansichten](muellermilch_holder/muellermilch_holder_views.png)

<details>
<summary>Schnittansicht anzeigen</summary>

![Müller-Milch-Schreibtischhalter Schnittansicht](muellermilch_holder/muellermilch_holder_section_views.png)

</details>

**Highlights:**
- **Kippsicherer Stand:** Breiter Standfuß (`Ø 108 mm`) mit `45°`-Übergangsschürze und `96 mm` Gesamthöhe (über dem Schwerpunkt der Flasche).
- **Klapperfreier Sitz:** `Ø 76,5 mm` Innenbohrung mit 4 internen Führungsrippen (`Ø 75,0 mm` effektiv) und `45°`-Einführtrichter oben.
- **Durchdachte Details:** Ergonomischer `36 mm` Front-Ausschnitt zum Greifen, zentrales `22 mm` Bodenloch + 6 radiale Bodenrippen gegen Kondenswasser und Ansaugeffekt sowie 9 äußere Griffrippen.
- **Dekorative Ausschnitte:** 12 symmetrisch platzierte 5-blättrige Blumen-Ausschnitte (im Skript über `ENABLE_FLOWER_CUTOUTS` einfach an-/abschaltbar).
- **Stützfrei druckbar:** Alle Überhänge sind `≤ 45°`.

**Enthaltene Dateien:**
- [`muellermilch_holder.py`](muellermilch_holder/muellermilch_holder.py) – Parametrisches `build123d`-Skript
- [`muellermilch_holder.stl`](muellermilch_holder/muellermilch_holder.stl) – Druckfertiges STL-Modell
- [`muellermilch_holder.step`](muellermilch_holder/muellermilch_holder.step) – STEP-Volumenmodell
- [`muellermilch_holder.svg`](muellermilch_holder/muellermilch_holder.svg) – 2D-Ansicht

---

## Druckempfehlungen (FDM)

Alle Modelle liegen bereits richtig ausgerichtet auf `Z = 0` und benötigen **keine Stützstrukturen**:

- **Material:** PLA oder PETG (für den Kühlschrank-Getränkestapler und Flaschenhalter eignet sich PETG besonders gut wegen Feuchtigkeit/Reinigung)
- **Düse / Schichthöhe:** `0,4 mm` Düse, `0,2 mm` Schichthöhe
- **Wandlinien / Infill:** 3 Wandlinien, 15–20 % Gyroid- oder Grid-Infill
- **Stützen:** Aus (`0 %`)

## Modelle parametrisch anpassen

Alle Maße sind am Anfang der jeweiligen `.py`-Dateien als Konstanten definiert (z. B. Flaschendurchmesser, Schwalbenschwanz-Toleranz `DOVETAIL_CLEARANCE_MM` oder `ENABLE_FLOWER_CUTOUTS`).

```bash
pip install build123d
python modular_spice_rack/modular_spice_rack.py
```

*(Hinweis: `modular_spice_rack.py` exportiert die Endkappen und die 4-teilige Baugruppe direkt beim Ausführen; bei allen Skripten steht das erzeugte Hauptteil in der Variable `result`, z. B. für `export_stl(result, ...)` oder `ocp_vscode`.)*

## Lizenz

Dieses Projekt steht unter der [MIT-Lizenz](LICENSE).
