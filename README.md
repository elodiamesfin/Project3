# Project 3

This application allows users to save expenses to a file, MySQL database, or both.

## Setup

- Start MySQL in MAMP.
- Configure `config/database.yaml` using `config/database.example.yaml`.
- Add MySQL to your system PATH.
- Install dependencies: `./build.sh --install`
- Initialize the database: `./build.sh --initialize-database`

Database initialization deletes existing database records.

## Run

`./build.sh --runmain`
