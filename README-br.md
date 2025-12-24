<p align="center">
  🇧🇷 <strong>Português</strong> |
  🇺🇸 <a href="README.md">English</a>
</p>

Este projeto foi criado para fins de aprendizado, com foco no consumo de API, multitarefas e desenvolvimento de interface gráfica com PySide6.

![alt text](image.png)

# Pokédex Desktop (PySide6)

Aplicação desktop desenvolvida em Python com PySide6 que consome dados da [PokéAPI](https://pokeapi.co) e exibe as seguintes informações na interface gráfica:

- ID  
- Nome  
- Tipos  
- Habilidades  
- Descrição  

## Funcionalidades

A interface gráfica possui:

- Campo para inserção do nome ou ID do Pokémon 
- Botão para buscar o Pokémon  
- Botão para ir para o próximo Pokémon  
- Botão para ir para o Pokémon anterior  

## Atalhos de teclado

- **Enter / Return** — Buscar Pokémon  
- **Seta esquerda** — Pokémon anterior  
- **Seta direita** — Próximo Pokémon  
- **Esc** — Fecha a aplicação

## Requisitos

Para executar o projeto, é necessário instalar:

- PySide6 >= 6.10  
- requests >= 2.32  

## Tecnologias utilizadas

- Python
- PySide6
- Requests
- PokéAPI

## Execução

Após clonar o repositório e instalar as dependências:

```bash
pip install -r requirements.txt
python main.py
```

## Estrutura do projeto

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