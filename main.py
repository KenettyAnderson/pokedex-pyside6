import sys
import ctypes
from api.fetcher import pokemon_data_collection, collect_flavor_pokemon, fetch_poke_img_bytes
from ui import style_pokedex

from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout, 
                               QGridLayout, QPushButton, QLabel, 
                               QLineEdit, QMessageBox)
from PySide6.QtGui import (QPixmap, QFontDatabase, QIcon, 
                           QShortcut, QKeySequence)
from PySide6.QtCore import Qt, QObject, QThread, Signal

# Colocando fazendo o icone aparecer na barra inferior do windows
myappid = u"pokedex.app.v1"
ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)

ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
    "pokedex.app.v1"
)

class Collector(QObject):
    success = Signal(dict)
    error = Signal(str)
    finished = Signal()

    def __init__(self, name_or_id):
        super().__init__()
        self.name_or_id = name_or_id

    def run(self):
        try:
            pokemon_data = pokemon_data_collection(self.name_or_id)
            if not pokemon_data:
                raise ValueError('Pokemon not found.')
            
            flavor_text = collect_flavor_pokemon(self.name_or_id)
            
            pokemon_data['flavor'] = flavor_text if flavor_text else "No description available."

            if pokemon_data.get('image'):
                pokemon_data['image_bytes'] = fetch_poke_img_bytes(pokemon_data['image'])
            else:
                pokemon_data['image_bytes'] = None

            self.success.emit(pokemon_data)

        except Exception as e:
            self.error.emit(str(e) or "Unexpected error occurred.")

        finally:
            self.finished.emit()

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Pokedex')
        self.setWindowIcon(QIcon("assets/icon_pokeball"))
        self.setFixedSize(600, 400)
        self.setStyleSheet('background-color: #D30A40')
        self.setFocus()

        self.current_id = 0        

        # Creating the main layout
        main_layout = QGridLayout(self)

        # Creating info_widget and info_layout
        info_widget = QWidget()
        info_layout = QGridLayout()
        info_widget.setStyleSheet("background-color: #444444; border-radius: 12px;")
        info_widget.setFixedWidth(294)
        info_widget.setLayout(info_layout)

        # Creating side_widget and side_layout
        side_widget = QWidget()
        side_layout = QGridLayout()
        side_widget.setLayout(side_layout)
        side_widget.setFixedWidth(280)

        # Puting info_widget and side_widget into main_layout
        main_layout.addWidget(info_widget, 0, 0)
        main_layout.addWidget(side_widget, 0, 1)


        label_name = style_pokedex.layout_en.get('name')
        label_type = style_pokedex.layout_en.get('types')
        label_ability = style_pokedex.layout_en.get('abilities')
        label_placaholder = style_pokedex.layout_en.get('name_id')
        search_button = style_pokedex.layout_en.get('search')
        previous_button = style_pokedex.layout_en.get('previous')
        next_button = style_pokedex.layout_en.get('next')
        
        # Creating space to input name or id
        self.input = QLineEdit(placeholderText= label_placaholder)
        self.input.setFixedSize(125, 40)
        self.input.setStyleSheet(style_pokedex.input_conf)
        side_layout.addWidget(self.input, 0, 2, alignment=Qt.AlignCenter | Qt.AlignTop)

        # Creating the search button
        self.search_button = QPushButton(search_button)
        self.search_button.setFixedSize(125, 40)
        side_layout.addWidget(self.search_button, 0, 3, alignment=Qt.AlignCenter | Qt.AlignTop)
        self.search_button.setStyleSheet(style_pokedex.button_conf)

        # Previous button — navigates to the previous Pokemon
        self.previous_button = QPushButton(previous_button)
        self.previous_button.setFixedSize(125, 40)
        side_layout.addWidget(self.previous_button, 4, 2, alignment=Qt.AlignCenter | Qt.AlignBottom)
        self.previous_button.setStyleSheet(style_pokedex.button_conf)
        self.previous_button.clicked.connect(self.previous_pokemon)

        # Next button - navigates to the next Pokemon
        self.next_button = QPushButton(next_button)
        self.next_button.setFixedSize(125, 40)
        side_layout.addWidget(self.next_button, 4, 3, alignment=Qt.AlignCenter | Qt.AlignBottom)
        self.next_button.setStyleSheet(style_pokedex.button_conf)
        self.next_button.clicked.connect(self.next_pokemon)           
        
        # Shortcuts 

        self.search_button.clicked.connect(self.start_pokemon_search)

        # Enter > Search
        self.shortcut_enter = QShortcut(QKeySequence("Enter"), self)
        self.shortcut_enter.activated.connect(self.search_button.animateClick)

        # Return > Search
        self.shortcut_return = QShortcut(QKeySequence("Return"), self)        
        self.shortcut_return.activated.connect(self.search_button.animateClick)

        # Left > Previous Pokemon
        self.shortcut_left = QShortcut(QKeySequence("Left"), self)
        self.shortcut_left.activated.connect(self.previous_button.animateClick)

        # Right > Next Pokemon
        self.shortcut_right = QShortcut(QKeySequence("Right"), self)
        self.shortcut_right.activated.connect(self.next_button.animateClick)

        # Esc > Exit the pokedex
        self.shortcut_esc = QShortcut(QKeySequence("Esc"), self)
        self.shortcut_esc.activated.connect(self.close)

        # Creating space for the pokemon id
        self.id = QLabel('ID: ')
        self.id.setStyleSheet(style_pokedex.info_conf)
        self.id.setFixedSize(250, 25)
        info_layout.addWidget(self.id, 0, 0)

        # Creating space for the pokemon name
        self.name = QLabel(label_name)
        self.name.setStyleSheet(style_pokedex.info_conf)
        self.name.setFixedSize(250, 25)
        info_layout.addWidget(self.name, 1, 0)

        # Creating space for the pokemon image
        self.img_label = QLabel()
        self.img_label.setObjectName("IMGLabel")
        self.img_label.setStyleSheet(style_pokedex.img_conf)
        self.img_label.setFixedSize(260, 260)
        self.img_label.setAlignment(Qt.AlignCenter)
        side_layout.addWidget(self.img_label, 1, 2, 3, 2)

        # Creating space for the pokemon types
        self.type_label = QLabel(label_type)
        self.type_label.setStyleSheet(style_pokedex.info_conf)
        self.type_label.setFixedSize(250, 25)
        info_layout.addWidget(self.type_label, 2, 0)

        # Creating container for types buttons
        self.type_container = QWidget()
        self.types_layout = QVBoxLayout()
        self.type_container.setLayout(self.types_layout)
        info_layout.addWidget(self.type_container, 2, 0, 1, 1, alignment=Qt.AlignTop) # Adding the container
        info_layout.addWidget(self.type_label, 2, 0, alignment=Qt.AlignTop)
        info_layout.addWidget(self.type_container, 2, 0, alignment=Qt.AlignBottom | Qt.AlignLeft)

        # Creating space for abilities
        self.ability = QLabel(label_ability)
        self.ability.setStyleSheet(style_pokedex.info_conf)
        self.ability.setFixedSize(250, 100)
        info_layout.addWidget(self.ability, 3, 0)

        # Creating space for description pokemon
        self.flavor = QLabel()
        self.flavor.setStyleSheet("background-color: #E3E3E3; border: 2px solid #888; border-radius: 12px; margin-right: 6px; color: #000000; font-family: Oxanium; font-size: 12px; padding: 5px;")
        self.flavor.setWordWrap(True)
        self.flavor.setFixedSize(280, 100)
        self.flavor.setAlignment(Qt.AlignCenter)
        info_layout.addWidget(self.flavor, 4, 0)


    def start_pokemon_search(self, id_to_search=None):
        """
        This function is called by clicking the button.
        It delegates the search to Collector().
        """
        if id_to_search:
            name_or_id = id_to_search
        else:
            name_or_id = self.input.text() or self.current_id
        
        if not name_or_id:
            return

        # Disabling buttons to avoid multiple clicks
        self.buttons_shortcuts = [
            self.search_button,
            self.next_button,
            self.previous_button,
            self.shortcut_enter,
            self.shortcut_return,
            self.shortcut_left,
            self.shortcut_right,
            self.shortcut_esc            
        ]

        for bs in self.buttons_shortcuts:
            bs.setEnabled(False)


        # Creating a thread and worker for data collection        
        self.thread = QThread()
        self.worker = Collector(name_or_id)
        self.worker.moveToThread(self.thread)        

        # Connects worker signals to callback functions
        self.worker.success.connect(self.search_success)
        self.worker.error.connect(self.search_error)
        
        # Connects the thread signals
        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)

        # Start background worker (non-blocking UI)
        self.thread.started.connect(self.worker.run)        
        self.thread.start()


    def search_success(self, poke_data):
        """
        This function updates the UI when the thread finishes successfully.
        """

        _data = poke_data

        self.img_label.clear()
        self._clear_layout(self.types_layout)        
                    
        # Update the UI
        self.id.setText(f"ID: {_data['id']}")
        self.name.setText(f"NAME: {_data['name'].capitalize()}")

        self.ability.setText(
                "ABILITIES:\n" + "\n".join (h.capitalize() for h in _data['abilities'])
            )

        self.flavor.setText(_data['flavor'])                                           # Use the flavor text already searched
        
        # Types buttons
        for tipo in _data['types']:
            t_btn = QPushButton(tipo.upper())
            t_btn.setEnabled(False)
            t_btn.setFixedSize(75, 20)
            collor = style_pokedex.type_colors.get(tipo.lower(), '#A8A878')
            t_btn.setStyleSheet(f"""
                background-color: {collor};
                border: none;
                color: white;
                font-weight: bold;
                font-size: 15px;
                font-family: Oxanium;
                border: 1px solid #999;
                border-radius: 4px;
            """)
            self.types_layout.addWidget(t_btn, alignment=Qt.AlignRight)
        
        self.input.clear()

        self.current_id = _data['id']            
        
        # Update image
        if _data.get('image_bytes'):
            pixmap = QPixmap()
            pixmap.loadFromData(_data['image_bytes'])
            self.img_label.setPixmap(
                pixmap.scaled(
                    200,
                    200,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )            
        
        # Reactivating the buttons and shortcuts
        for bs in self.buttons_shortcuts:
            bs.setEnabled(True)

        self.setFocus()

    def search_error(self, error_msg):
            """
            This function updates the UI when the thread fails.
            """

            pokemon_not_found = QMessageBox()
            pokemon_not_found.setIcon(QMessageBox.Information)
            pokemon_not_found.setWindowTitle('Notice')
            pokemon_not_found.setText('Pokemon not found.')
            pokemon_not_found.exec()

            # Update the UI
            self.id.setText(f"ID: ")
            self.name.setText(f"NAME: ")
            self.ability.setText(f"ABILITIES: ")
            self.flavor.setText("")
            self.current_id = 0
            self.img_label.clear()
            self.input.clear()
            self._clear_layout(self.types_layout)

            # Reactiving the buttons and shortcuts
            for bs in self.buttons_shortcuts:
                bs.setEnabled(True)            

    def _clear_layout(self, layout):
        """Safely removes and delete all layouts from widgets."""
        if layout is not None:
            while layout.count():
                item = layout.takeAt(0)
                widget = item.widget()
                if widget is not None:
                    widget.deleteLater()

    def next_pokemon(self):
        '''
        Goes to the next pokemon.
        '''
        self.current_id += 1
        if self.current_id == 0: self.current_id = 1                        # Prevents searching for ID 0
        self.start_pokemon_search(self.current_id)

    def previous_pokemon(self):
        '''
        Returns to the previous pokemon.
        '''
        self.current_id -= 1                                                
        if self.current_id <= 0: self.current_id = 1                        # Prevents searching ID = 0 or negative
        self.start_pokemon_search(self.current_id)

    

if __name__ == "__main__":                                                       # Thread protection
    app = QApplication(sys.argv)
    QFontDatabase.addApplicationFont("assets/fonts/static/Oxanium-Medium.ttf")
    app.setWindowIcon(QIcon("assets/icon_pokeball"))
    window = MainWindow()
    window.show()
    sys.exit(app.exec())