
type_colors = {
    "fire": "#F08030",
    "water": "#6890F0",
    "grass": "#78C850",
    "electric": "#F8D030",
    "ice": "#98D8D8",
    "fighting": "#C03028",
    "poison": "#A040A0",
    "ground": "#E0C068",
    "flying": "#A890F0",
    "psychic": "#F85888",
    "bug": "#A8B820",
    "rock": "#B8A038",
    "ghost": "#705898",
    "dragon": "#7038F8",
    "dark": "#705848",
    "steel": "#B8B8D0",
    "fairy": "#EE99AC",
    "normal": "#A8A878",
}

layout_en = {
    "name": 'NAME',
    "types": 'TYPES: ',
    "abilities": 'ABILITIES: ',
    "name_id": 'Name or ID',
    "search": 'Search',
    "previous": 'Previous',
    "next": 'Next'
}

layout_colors = {
    "bg": "#D30A40",
    "black": "#0c0c0c"
}

button_conf = """
    QPushButton {
        background-color: #444444;
        color: #FFFFFF;
        font-family: Oxanium;
        font-size: 20px;
        border-radius: 8px;
        border: 2px solid #888;
        padding: 6px 12px;    
        }
    QPushButton:hover {
        background-color: #666666;
    }    
    QPushButton:pressed {
        background-color: #333333;
        border-color: #555;
    }
    """

info_conf = """
    QLineEdit {
        color: #FFFFFF;
        font-family: Oxanium;
        font-size: 20px;
        border-radius: 8px;
        padding: 6px 12px;
        }

    QLabel {
        color: #FFFFFF;
        font-family: Oxanium;
        font-size: 20px;   
    }"""

img_conf = """
    #IMGLabel {
        background-color: #E3E3E3;
        border: 2px solid #888;
        border-radius: 12px;
    }"""

input_conf = """
    QLineEdit {
        color: #FFFFFF;
        font-family: Oxanium;
        font-size: 20px;
        border-radius: 8px;
        background-color: #444444;
        border: 2px solid #888
    }
"""