<p align="center">
  🇺🇸 <strong>English</strong> |
  🇧🇷 <a href="README.pt-BR.md">Português</a>
</p>

This project was created for learning purposes, focusing on API consumption, multithreading, and GUI development with PySide6.

# Pokédex Desktop (PySide6)

Desktop application developed in Python using PySide6 that consumes data from the [PokéAPI](https://pokeapi.co) and displays the following information in the user interface:

- ID  
- Name  
- Types  
- Abilities  
- Description  

## Features

The UI includes:

- Input field to search by Pokémon name or ID  
- Button to search for a Pokémon  
- Button to navigate to the next Pokémon entry  
- Button to navigate to the previous Pokémon entry  

## Keyboard Shortcuts

- **Enter / Return** — Search Pokémon  
- **Left Arrow** — Previous Pokémon  
- **Right Arrow** — Next Pokémon  
- **Esc** — Close the application  

## Requirements

To run the application, the following dependencies are required:

- PySide6 >= 6.10  
- requests >= 2.32  

## Technologies Used

- Python
- PySide6
- Requests
- PokéAPI

## Running the Application

After cloning the repository and installing the dependencies:

```bash
pip install -r requirements.txt
python main.py
```

## Project structure

```text
pokedex/
│
├── api/
│   └── fetcher.py
│
├── ui/
│   └── style_pokedex.py
│
├── assets/
│   ├── fonts/
│   └── icon_pokeball
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```


![alt text](image.png)