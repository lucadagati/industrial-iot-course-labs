import pygame  # Importa il modulo pygame per la grafica
import random  # Importa il modulo random per generare valori casuali

# Definisce la classe CANNode
class CANNode:
    def __init__(self, name, position):
        self.name = name
        self.position = position
        self.image = pygame.image.load(f'{name}.png')  # Carica l'immagine del nodo

    def generate_data(self):
        # Genera dei dati casuali in base al nome del nodo
        if self.name == 'motore':
            return '00001010: Motore ON'
        elif self.name == 'freni':
            return '00100100: Freni attivati'
        elif self.name == 'airbag':
            return '01011000: Airbag attivato'
        elif self.name == 'luci':
            return '01111110: Luci accese'

# Definisce la classe CANMessage
class CANMessage:
    def __init__(self, source, destination, data, priority):
        self.source = source
        self.destination = destination
        self.data = data
        self.position = (source.position[0] + 32, source.position[1])  # Posizione iniziale del messaggio
        self.speed = 2  # Velocità del messaggio
        self.priority = priority

# Crea la lista dei nodi
def create_nodes():
    nodes = [
        CANNode('motore', (100, 100)),
        CANNode('freni', (300, 100)),
        CANNode('airbag', (500, 100)),
        CANNode('luci', (700, 100)),
    ]
    return nodes

# Crea un nuovo messaggio
def create_message(nodes):
    source = random.choice(nodes)  # Sceglie una sorgente casuale
    destination = random.choice(nodes)  # Sceglie una destinazione casuale
    while destination == source:  # Assicura che la destinazione sia diversa dalla sorgente
        destination = random.choice(nodes)
    data = source.generate_data()  # Genera i dati del messaggio
    priority = int(data.split(':')[0], 2)  # Estrae la priorità dal primo byte dei dati
    print(f'\nNuovo messaggio creato da {source.name} a {destination.name} con dati: {data} Priorità: {priority}')
    return CANMessage(source, destination, data, priority)

# Aggiorna la posizione dei messaggi
def update_messages(messages, errors):
    # Ordina i messaggi in base alla priorità (valori più bassi hanno priorità più alta)
    messages.sort(key=lambda msg: msg.priority)

    for message in messages:
        if message.position[0] < message.destination.position[0] and not errors:  # Se il messaggio non è arrivato alla destinazione e non ci sono errori
            message.position = (message.position[0] + message.speed, message.position[1])  # Sposta il messaggio verso la destinazione
        else:
            print(f'Messaggio ricevuto da {message.destination.name} da {message.source.name} con dati: {message.data} Priorità: {message.priority}')  # Stampa il messaggio ricevuto
            messages.remove(message)  # Rimuove il messaggio dalla lista
            print('----')

# Disegna il testo sulla schermata
def draw_text(screen, text, position, color=(0, 0, 0), size=24):
    # Crea una nuova superficie di testo
    font = pygame.font.Font(None, size)
    text_surface = font.render(text, True, color)
    # Disegna la superficie di testo sulla schermata
    screen.blit(text_surface, position)

def draw(screen, nodes, messages):
    # Pulisce la schermata con il colore bianco
    screen.fill((255, 255, 255))

    for node in nodes:
        # Disegna l'immagine del nodo sulla schermata
        screen.blit(node.image, node.position)

    for message in messages:
        # Disegna un cerchio blu per rappresentare il messaggio sulla schermata
        pygame.draw.circle(screen, (0, 0, 255), message.position, 8)
        # Disegna il testo del messaggio sulla schermata
        draw_text(screen, message.data, message.position)

    for node in nodes:
        # Disegna il nome del nodo sotto l'immagine sulla schermata
        draw_text(screen, node.name, (node.position[0], node.position[1] + 64))

    pygame.display.flip()  # Aggiorna la schermata

def main():
    pygame.init()  # Inizializza il modulo pygame
    screen = pygame.display.set_mode((1000, 500))  # Crea la schermata
    pygame.display.set_caption('CANBus Adventure: Il viaggio dei segnali')

    pygame.mixer.init()  # Inizializza il mixer per gli effetti sonori
    error_sound = pygame.mixer.Sound('error_sound.wav')  # Carica l'effetto sonoro per gli errori

    nodes = create_nodes()  # Crea la lista dei nodi
    messages = []  # Crea la lista dei messaggi
    errors = False  # Imposta gli errori a False
    error_duration = 0  # Imposta la durata dell'errore a 0
    error_probability = 0.1  # Probabilità di 10% che si verifichi un errore

    clock = pygame.time.Clock()  # Crea un oggetto Clock per gestire il framerate
    message_timer = 0  # Inizializza il timer dei messaggi
    error_timer = 0  # Inizializza il timer degli errori

    running = True  # Imposta la variabile di controllo del ciclo a True
    while running:
        clock.tick(60)  # Limita il framerate a 60 FPS
        message_timer += 1  # Incrementa il timer dei messaggi
        error_timer += 1  # Incrementa il timer degli errori

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False  # Se l'utente chiude la finestra, esce dal ciclo

        if message_timer % 120 == 0:
            message = create_message(nodes)  # Crea un nuovo messaggio
            messages.append(message)  # Aggiunge il messaggio alla lista dei messaggi
            print('----')

        if error_timer % 240 == 0:
            if not errors and random.random() < error_probability:
                errors = True  # Imposta gli errori a True
                error_duration = random.randint(60, 600)  # Durata dell'errore tra 1 e 10 secondi
                error_timer = 0
                error_sound.play()
                print(f'Errore nella comunicazione. I messaggi non possono essere inviati per {error_duration // 60} secondi.')
            elif errors and error_timer >= error_duration:
                errors = False
                error_timer = 0
                print('Errore risolto. I messaggi possono essere inviati di nuovo.')

        update_messages(messages, errors)
        draw(screen, nodes, messages)

    pygame.mixer.quit()
    pygame.quit()

if __name__ == '__main__':
    main()
