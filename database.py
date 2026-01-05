# © 2025 Bastian Rentzsch. All rights reserved.

import sqlite3 # Used for SQLite database operations
import os # Imports os for relative paths

def connction_open():
    connction = sqlite3.connect(os.path.dirname(__file__) + '/assets/hangman.db') # Opens database file
    cursor = connction.cursor() # Creates cursor object
    return connction, cursor # Returns both

def database_setup():
    connction, cursor = connction_open() # Opens DB connection
    # ASCII art for each hangman stage
    # First hangman state
    hangman_start = """
     .-----.
     |     |
     |     |
     |     
     |    
     |    
     |    
     |
_____|________
    """
    # Second state
    hangman_one = """
     .-----.
     |     |
     |     |
     |     O
     |    
     |    
     |   
     |
_____|________
    """
    # Third state
    hangman_two = """
     .-----.
     |     |
     |     |
     |     O
     |     |
     |     
     |    
     |
_____|________
    """
    # Fourth state
    hangman_three = """
     .-----.
     |     |
     |     |
     |     O
     |     |
     |     |
     |    
     |
_____|________
    """
    # Fifth state
    hangman_four = r"""
     .-----.
     |     |
     |     |
     |     O
     |    \|
     |     |
     |    
     |
_____|________
    """
    # Sixth state
    hangman_five = r"""
     .-----.
     |     |
     |     |
     |     O
     |    \|/
     |     |
     |    
     |
_____|________
    """
    # Seventh state
    hangman_six = r"""
     .-----.
     |     |
     |     |
     |     O
     |    \|/
     |     |
     |    / 
     |
_____|________
    """
    # Final state
    hangman_end = r"""
     .-----.
     |     |
     |     |
     |     O
     |    \|/
     |     |
     |    / \
     |
_____|________
    """
    # Title ASCII art
    title_art = r""" __    __       ___      .__   __.   _______ .___  ___.      ___      .__   __. 
|  |  |  |     /   \     |  \ |  |  /  _____||   \/   |     /   \     |  \ |  | 
|  |__|  |    /  ^  \    |   \|  | |  |  __  |  \  /  |    /  ^  \    |   \|  | 
|   __   |   /  /_\  \   |  . `  | |  | |_ | |  |\/|  |   /  /_\  \   |  . `  | 
|  |  |  |  /  _____  \  |  |\   | |  |__| | |  |  |  |  /  _____  \  |  |\   | 
|__|  |__| /__/     \__\ |__| \__|  \______| |__|  |__| /__/     \__\ |__| \__| """
    # Main Menu ASCII art
    main_menu = r"""_  _ ____ _ _  _    _  _ ____ _  _ _  _ 
|\/| |__| | |\ |    |\/| |___ |\ | |  | 
|  | |  | | | \|    |  | |___ | \| |__|"""
    # Options ASCII art
    options = r"""____ ___  ___ _ ____ _  _ ____ 
|  | |__]  |  | |  | |\ | [__  
|__| |     |  | |__| | \| ___] """
    hangman_art = [hangman_start, hangman_one, hangman_two, hangman_three, hangman_four, hangman_five, hangman_six, hangman_end, title_art, main_menu, options]
    cursor.execute("CREATE TABLE IF NOT EXISTS hangman_art (id INTEGER PRIMARY KEY AUTOINCREMENT, art TEXT UNIQUE)") # Create the table hangman_art with columns id, 
                                                                                                                     # art if it does not exists
    # Inserts all ASCII art into the hangman_art table
    for h in hangman_art:
        try:
            cursor.execute("INSERT INTO hangman_art (art) VALUES (?)", (h, )) # Insert into DB ASCII art if not a duplicate
        except:
            pass # Ignores duplicates
    
    # Defines two strings: available letters + empty guessed letters
    letters = [
        "Available Letters:!\nA!B!C!D!E!F!G!H!I!J!K!L!M!\nN!O!P!Q!R!S!T!U!V!W!X!Y!Z", 
        "Guessed Letters:!\n ! ! ! ! ! ! ! ! ! ! ! ! !\n ! ! ! ! ! ! ! ! ! ! ! ! "
    ]
    
    cursor.execute("CREATE TABLE IF NOT EXISTS start_letters (id INTEGER PRIMARY KEY AUTOINCREMENT, letters_string TEXT UNIQUE)") # Create the table start_letters with columns 
                                                                                                                                  # id, letter_strings if it does not exists
    for l in letters:
        try:
            cursor.execute("INSERT INTO start_letters (letters_string) VALUES (?)", (l, )) # Insert into DB letter strings if not a duplicate
        except:
            pass # Ignore duplicates
    
    connction.commit() # Save changes

    cursor.execute("CREATE TABLE IF NOT EXISTS words (id INTEGER PRIMARY KEY AUTOINCREMENT, word TEXT UNIQUE, hint TEXT)") # Create the table words with columns id, word, 
                                                                                                                           # hint if it does not exists
    # Opens the text file containing words and hints
    with open(os.path.dirname(__file__) + '/assets/Words.txt') as f:
        words = f.read().splitlines() # Reads each word line and save each line separated in one list
    
    # Inserts each word and hint into the table
    for word in words:
        w = word.split(" - ") # Splits into word and hint
        try:
            cursor.executemany("INSERT INTO words (word, hint) VALUES (?, ?)", (w,)) # Insert into DB word and hint if not a duplicate
            connction.commit() # Save changes
        except:
            pass # Ignore duplicates

    # Defines starting values: which background music plays from the start and its volume
    player_value = [("in_game_music", 3), ("in_game_music_volume", 50)]
    cursor.execute("CREATE TABLE IF NOT EXISTS player_values (designation TEXT PRIMARY KEY, value INTEGER)") # Create the table player with columns designation, 
                                                                                                             # value if it does not exists
    for pv in player_value:
        try:
            cursor.executemany("INSERT INTO player_values (designation, value) VALUES (?, ?)", (pv, )) # Insert into player_values if not a duplicate
        except:
            pass # Ignore duplicates
    connction.commit() # Save changes

    connction.close() # Closes DB

def get_art(id):
    connction, cursor = connction_open() # Opens DB connection
    data = cursor.execute("SELECT art FROM hangman_art WHERE id = ?", (id,)).fetchone() # Get ASCII art from DB where id is identical
    connction.close() # Closes DB
    return data[0] # Returns ASCII art string

def get_start_letters(id):
    connction, cursor = connction_open() # Opens DB connection
    data = cursor.execute("SELECT letters_string FROM start_letters WHERE id = ?", (id,)).fetchone() # Get letter strings from DB where id is identical
    connction.close() # Closes DB
    return data[0].split("!") # Returns list from a string split at '!'

def get_hidden_word_hint():
    import random # Used for to random values
    connction, cursor = connction_open() # Opens DB connection

    max_id = cursor.execute("SELECT id FROM words ORDER BY id DESC").fetchone() # Get highest id from DB
    id = random.randint(1, int(max_id[0])) # Chooses random ID within the range 1 to highest id in DB

    data = cursor.execute("SELECT word, hint FROM words WHERE id = ?", (id,)).fetchone() # Get one value (word and hint) from DB where id is identical
    connction.close() # Closes DB
    return data[0], data[1] # Returns word, hint as two values

def check_word_in_db(word):
    connction, cursor = connction_open() # Opens DB connection
    check_word = cursor.execute("SELECT word FROM words WHERE word = ?", (word,)).fetchone() # Get word if it exists, else get None
    connction.close() # Closes DB
    return check_word # Returns check_word

def add_new_word_hint_to_db(word, hint):
    connction, cursor = connction_open() # Opens DB connection
    try:
        cursor.execute("INSERT INTO words (word, hint) VALUES (?, ?)", (word, hint)) # Insert into DB word and hint
        is_done = True # Set flag to True if successfully added
    except:
        is_done = False # Set flag to False if not successfully added
    connction.close() # Closes DB
    return is_done # Returns flag is_done

def get_game_volume():
    connction, cursor = connction_open() # Opens DB connection
    volume = cursor.execute("SELECT value FROM player_values WHERE designation = 'in_game_music_volume'").fetchone() # Get the value volume from DB where designation 
                                                                                                                     # is 'in_game_music_volume'
    connction.close() # Closes DB
    return volume[0] / 100 # Returns float value

def set_game_volume(volume):
    connction, cursor = connction_open() # Opens DB connection
    cursor.execute("UPDATE player_values SET value = ? WHERE designation = 'in_game_music_volume'", (volume,)) # Updates the value for in_game_music_volume 
    connction.commit() # Save changes
    connction.close() # Closes DB

def get_game_music():
    connction, cursor = connction_open() # Opens DB connection
    id = cursor.execute("SELECT value FROM player_values WHERE designation = 'in_game_music'").fetchone() # Get the value volume from DB where designation is 'in_game_music'
    connction.close() # Closes DB
    return id[0] # Returns id for in-game music

def set_game_music(id):
    connction, cursor = connction_open() # Opens DB connection
    cursor.execute("UPDATE player_values SET value = ? WHERE designation = 'in_game_music'", (id,)) # Updates the value for in_game_music 
    connction.commit() # Save changes
    connction.close() # Closes DB