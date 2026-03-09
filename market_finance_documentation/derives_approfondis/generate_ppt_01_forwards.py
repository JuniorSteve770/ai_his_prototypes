import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

# --- Color Palette (Hilbert IS inspired / Professional Finance) ---
# Dark Blue: #0B2545 (Deep Navy)
# Accent Blue: #1E88E5 (Vibrant Blue)
# Light Grey: #F4F6F8 (Background)
# White: #FFFFFF
# Text Dark: #333333

COLOR_PRIMARY = RGBColor(11, 37, 69)      # Deep Navy
COLOR_ACCENT = RGBColor(0, 114, 206)      # Hilbert Blue-ish
COLOR_BG = RGBColor(245, 247, 250)        # Very light grey
COLOR_TEXT_MAIN = RGBColor(50, 50, 50)    # Dark Grey
COLOR_TEXT_LIGHT = RGBColor(255, 255, 255) # White

def create_presentation(output_file):
    prs = Presentation()
    
    # Set slide width/height to 16:9 (default is 4:3 often in older versions, but let's ensure)
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # --- Helper Functions ---
    def apply_slide_background(slide):
        """Applies the standard light grey background to a slide."""
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = COLOR_BG

    def add_decorative_header(slide, title_text):
        """Adds a styled header with a colored strip and title."""
        # Blue strip at the top
        shape = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, 
            0, 0, prs.slide_width, Inches(1.2)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = COLOR_PRIMARY
        shape.line.fill.background() # No border

        # Title Text
        text_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), prs.slide_width - Inches(1), Inches(0.8))
        tf = text_box.text_frame
        p = tf.add_paragraph()
        p.text = title_text
        p.font.name = 'Calibri (Body)'
        p.font.size = Pt(32)
        p.font.bold = True
        p.font.color.rgb = COLOR_TEXT_LIGHT
        p.alignment = PP_ALIGN.LEFT
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE

        # Small Accent Line
        line = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, 
            Inches(0.5), Inches(1.15), Inches(2), Inches(0.05)
        )
        line.fill.solid()
        line.fill.fore_color.rgb = COLOR_ACCENT
        line.line.fill.background()

    def add_content_slide(prs, title_text, content_items):
        slide = prs.slides.add_slide(prs.slide_layouts[6]) # 6 is Blank Layout
        apply_slide_background(slide)
        add_decorative_header(slide, title_text)
        
        # Main Content Text Box
        left = Inches(0.8)
        top = Inches(1.6)
        width = prs.slide_width - Inches(1.6)
        height = prs.slide_height - Inches(2)
        
        txBox = slide.shapes.add_textbox(left, top, width, height)
        tf = txBox.text_frame
        tf.word_wrap = True
        
        for text, level in content_items:
            p = tf.add_paragraph()
            p.text = text
            p.level = level
            p.space_after = Pt(14)
            p.space_before = Pt(0) if level > 0 else Pt(10)
            
            # Bullet styling
            p.font.name = 'Calibri'
            p.font.size = Pt(22) if level == 0 else Pt(18)
            p.font.color.rgb = COLOR_TEXT_MAIN

        return slide

    def create_title_slide(prs):
        slide = prs.slides.add_slide(prs.slide_layouts[6]) # Blank
        # Rich Dark Blue Background
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = COLOR_PRIMARY
        
        # Decorative visual elements (Right side accent)
        shape = slide.shapes.add_shape(
            MSO_SHAPE.RIGHT_TRIANGLE, 
            Inches(8), 0, Inches(5.33), Inches(7.5)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(20, 45, 80) # Slightly lighter navy
        shape.line.fill.background()

        # Title Text
        title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(2))
        tf = title_box.text_frame
        p = tf.add_paragraph()
        p.text = "Module 01 — Forwards"
        p.font.size = Pt(54)
        p.font.bold = True
        p.font.color.rgb = COLOR_TEXT_LIGHT
        p.font.name = 'Calibri Light'
        
        p = tf.add_paragraph()
        p.text = "Les Fondamentaux"
        p.font.size = Pt(40)
        p.font.color.rgb = COLOR_ACCENT
        p.font.bold = True

        # Subtitle / Footer
        sub_box = slide.shapes.add_textbox(Inches(1), Inches(5.5), Inches(8), Inches(1))
        tf = sub_box.text_frame
        p = tf.add_paragraph()
        p.text = "Hilbert IS - Market Finance Documentation"
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(200, 200, 200)

    # --- Slide 1: Title Slide ---
    create_title_slide(prs)

    # --- Slide 2: Sommaire ---
    content = [
        ("1. Définition et Concept", 0),
        ("2. Exemple Concret (Boulanger et Meunier)", 0),
        ("3. Le Payoff (Profil de Gain)", 0),
        ("4. Le Risque de Contrepartie", 0),
        ("5. Différence Forward vs Spot", 0),
        ("6. Conclusion", 0)
    ]
    add_content_slide(prs, "Sommaire", content)

    # --- Slide 3: Définition et Concept ---
    content = [
        ("Un Forward est un accord 'ferme' de gré à gré (OTC) entre deux parties.", 0),
        ("Caractéristiques clés :", 0),
        ("Engagement d'acheter ou vendre un actif (Sous-jacent).", 1),
        ("À une date future précise (Maturité T).", 1),
        ("À un prix fixé aujourd'hui (Prix Forward K).", 1),
        ("Différence fondamentale avec les Options :", 0),
        ("Ce n'est PAS une option : vous ne pouvez pas changer d'avis.", 1),
        ("La transaction est OBLIGATOIRE à maturité.", 1),
    ]
    slide = add_content_slide(prs, "1. Définition et Concept", content)
    
    # Add emphasis box
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8), Inches(2.5), Inches(4.5), Inches(1.5))
    box.fill.solid()
    box.fill.fore_color.rgb = COLOR_ACCENT
    box.line.fill.background()
    tf = box.text_frame
    tf.text = "Concept Clé :\nOBLIGATION \n(pas de choix)"
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.size = Pt(24)

    # --- Slide 4: Exemple Concret ---
    content = [
        ("Scénario : Fixation du prix du blé pour dans 6 mois.", 0),
        ("Les Acteurs :", 0),
        ("Boulanger (Acheteur) : Veut se protéger contre la HAUSSE.", 1),
        ("Meunier (Vendeur) : Veut sécuriser son revenu contre la BAISSE.", 1),
        ("Le Contrat :", 0),
        ("'Dans 6 mois, je t'achète 1 tonne à 200€'", 1),
        ("Résultat si le blé est à 300€ :", 0),
        ("Le Boulanger paie 200€ (Gain de 100€ vs marché).", 1),
        ("Résultat si le blé est à 100€ :", 0),
        ("Le Boulanger paie tout de même 200€ (Perte d'opportunité).", 1),
    ]
    add_content_slide(prs, "2. Exemple : Le Boulanger et le Meunier", content)

    # --- Slide 5: Payoff ---
    content = [
        ("Le profil de gain est linéaire (Jeu à somme nulle).", 0),
        ("Acheteur (Position Longue) :", 0),
        ("Payoff = Spot Final (St) - Prix Fixé (K)", 1),
        ("Gagne si le marché monte.", 1),
        ("Vendeur (Position Courte) :", 0),
        ("Payoff = Prix Fixé (K) - Spot Final (St)", 1),
        ("Gagne si le marché baisse.", 1),
    ]
    add_content_slide(prs, "3. Le Payoff (Profil de Gain)", content)

    # --- Slide 6: Risque ---
    content = [
        ("Le Forward est un contrat OTC (Over-The-Counter).", 0),
        ("Pas de chambre de compensation (Clearing House).", 1),
        ("Risques majeurs :", 0),
        ("Risque de défaut (Faillite de la contrepartie).", 1),
        ("Si l'une des parties disparaît, le contrat ne vaut rien.", 1),
        ("Solutions bancaires :", 0),
        ("Lignes de crédit.", 1),
        ("CVA (Credit Valuation Adjustment) : le prix du risque.", 1),
    ]
    add_content_slide(prs, "4. Le Risque de Contrepartie", content)

    # --- Slide 7: Forward vs Spot ---
    content = [
        ("Spot (Marché au Comptant) :", 0),
        ("Échange immédiat (T+2 jours ouvrés).", 1),
        ("Logique : 'Je paie, je prends'.", 1),
        ("Forward (Marché à Terme) :", 0),
        ("Échange différé dans le temps.", 1),
        ("Le Prix Forward :", 0),
        ("Ce n'est PAS une prédiction du futur.", 1),
        ("C'est un calcul mathématique (Arbitrage).", 1),
        ("Prix Forward = Spot + Coût de Portage (Intérêts/Stockage).", 1),
    ]
    add_content_slide(prs, "5. Différence Forward vs Spot", content)

    # --- Slide 8: Conclusion ---
    content = [
        ("Résumé du module :", 0),
        ("Forward = Contrat ferme et obligatoire.", 1),
        ("Permet de fixer un prix futur aujourd'hui.", 1),
        ("Utilisé pour la couverture (Hedging) ou la spéculation.", 1),
        ("Attention au risque de contrepartie (Spécifique aux OTC).", 1),
        ("C'est la brique fondamentale de l'ingénierie financière.", 0)
    ]
    add_content_slide(prs, "Conclusion", content)

    # Save
    prs.save(output_file)
    print(f"Presentation saved to {output_file}")

if __name__ == "__main__":
    output_path = "01_forwards_fondamental.pptx"
    create_presentation(output_path)
