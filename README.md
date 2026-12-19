\# Rover Pilot

Sterowanie robotem FOSSBot w ROS 2 Jazzy kliknięciami w obraz kamery.

\## Instalacja

Wymagany WSL 2 (Ubuntu 24.04), Docker i Docker Compose.

git clone https://github.com/LRMPUT/FOSSBotEduSim.git

cd FOSSBotEduSim

bash build\_image.sh

Sklonuj to repozytorium do `ws\\\_fossbot/src/rover\\\_pilot`.

\## Uruchomienie

docker compose up --build

\## Sterowanie

\- Górna połowa obrazu: jazda do przodu.

\- Dolna połowa obrazu: jazda do tyłu.

\- Prawy przycisk: stop.

\- Automatyczne zatrzymanie po 2 sekundach.

Okno Telemetry pokazuje prędkość i pozycję X robota.

\## Zatrzymanie

docker compose down

\## Autor

Mateusz Czerniejewski

