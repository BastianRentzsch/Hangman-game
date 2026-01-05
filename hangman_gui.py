# © 2025 Bastian Rentzsch. All rights reserved.

import tkinter # Imports tkinter for GUI
from database import * # Imports all functions from own database module
import sounddevice, soundfile, numpy # Imports for music
import os # Imports os for relative paths

database_setup() # Creates DB if needed

# ---------------------- Global Values ---------------------- #

game_volume = get_game_volume()  # Initial volume
stream = None # placeholder for music

# ---------------------- Functions ---------------------- #

def play_soundeffect(id):
    match id:
        case 1:
            # 080205_Life Lost Game Over BY Freesound Community | Game Over Soundeffect
            soundeffect_file = os.path.dirname(__file__) + '/assets/sounds/effects/080205_life-lost-game-over-89697.wav' 
        case 2:
            # GoodResult BY unadamlar (Freesound) | Win Soundeffect
            soundeffect_file = os.path.dirname(__file__) + '/assets/sounds/effects/goodresult-82807.wav' 
        case 3:
            # Correct BY Eponn (Freesound) | Correct Guess Soundeffect
            soundeffect_file = os.path.dirname(__file__) + '/assets/sounds/effects/correct-6033.wav' 
        case 4:
            # negative_beeps BY themusicalnomad (Freesound) | Wrong Guess Soundeffect
            soundeffect_file = os.path.dirname(__file__) + '/assets/sounds/effects/negative_beeps-6008.wav' 
        case _:
            soundeffect_file = ""

    data, samplerate = soundfile.read(soundeffect_file, dtype = "float32") # Loads an audio file from sound_file
    
    if data.ndim == 1: # Checks if the audio is mono
        data = data[:, numpy.newaxis] # converts it to stereo

    def callback(outdata, frames, time, status):
        chunk = data[callback.pos:callback.pos + frames] # Extracts the next block of audio samples to play
        if len(chunk) < frames: # Checks if the end of the audio file has been reached
            chunk = numpy.pad(chunk, ((0, frames - len(chunk)), (0, 0))) # Pads the remaining samples with silence so the buffer has the required size
            raise sounddevice.CallbackStop # Stops the audio stream after the last samples are played
        outdata[:] = chunk * 1 # Writes the audio samples into the output buffer and play the audio at full volume
        callback.pos += frames # Advances the playback position for the next callback

    callback.pos = 0 # Initializes the playback position at the start of the audio

    effect_sound = sounddevice.OutputStream(samplerate = samplerate, channels = data.shape[1], callback = callback) # Creates a new output audio stream
    effect_sound.start() #Starts audio playback

def play_backgroundmusic(id):
    global stream, game_volume

    match id:
        case 1:
            # Pixel intro_1 BY yoshiyuki_tatsuya | Main Menu backgroundmusic
            sound_file = os.path.dirname(__file__) + '/assets/sounds/music/main menu/pixel-intro_1-417466.wav' 
        case 2:
            # Ambient_Lo-Fi BY Sonic289 | Options Menu backgroundmusic
            sound_file = os.path.dirname(__file__) + '/assets/sounds/music/options menu/ambient-_-lo-fi-375723.wav' 
        case 3:
            # Energetic BGM BY Sekuora | game backgroundmusic (1/12)
            sound_file = os.path.dirname(__file__) + '/assets/sounds/music/game/energetic-bgm-242515.wav' 
        case 4:
            # Party Game BGM BY Sekuora | game backgroundmusic (2/12)
            sound_file = os.path.dirname(__file__) + '/assets/sounds/music/game/party-game-bgm-242494.wav' 
        case 5:
            # Julia BY Grand_Project | game backgroundmusic (3/12)
            sound_file = os.path.dirname(__file__) + '/assets/sounds/music/game/julia-133094.wav' 
        case 6:
            # Flat (8-bit Gaming Music) INSTRUMENTAL BY SoundUniverseStudio | game backgroundmusic (4/12)
            sound_file = os.path.dirname(__file__) + '/assets/sounds/music/game/flat-8-bit-gaming-music-instrumental-211547.wav' 
        case 7:
            # 8bit short 04 _ 37sec Pixel Parade BY LoFi_Azuki_Latte | game backgroundmusic (5/12)
            sound_file = os.path.dirname(__file__) + '/assets/sounds/music/game/8bit-short-04-_-37sec-pixel-parade-330628.wav' 
        case 8:
            # 8bit short 09 _ 44sec BY LoFi_Azuki_Latte | game backgroundmusic (6/12)
            sound_file = os.path.dirname(__file__) + '/assets/sounds/music/game/8bit-short-09-_-44sec-330641.wav' 
        case 9:
            # 8bit short 13 _ 36sec BY LoFi_Azuki_Latte | game backgroundmusic (7/12)
            sound_file = os.path.dirname(__file__) + '/assets/sounds/music/game/8bit-short-13-_-36sec-330645.wav' 
        case 10:
            # 8bit short 15 _ 29sec BY LoFi_Azuki_Latte | game backgroundmusic (8/12)
            sound_file = os.path.dirname(__file__) + '/assets/sounds/music/game/8bit-short-15-_-29sec-330647.wav' 
        case 11:
            # ほのぼの ゆったりハッピーBGM BY Akiko_Shina | game backgroundmusic (9/12)
            sound_file = os.path.dirname(__file__) + '/assets/sounds/music/game/bgm-207019.wav' 
        case 12:
            # Byte Blast. 8 bit arcade music. Background music for video BY White_Records | game backgroundmusic (10/12)
            sound_file = os.path.dirname(__file__) + '/assets/sounds/music/game/byte-blast-8-bit-arcade-music-background-music-for-video-208780.wav' 
        case 13:
            # Video Game BY amanulqn | game backgroundmusic (11/12)
            sound_file = os.path.dirname(__file__) + '/assets/sounds/music/game/video-game-319205.wav' 
        case 14:
            # 8-Bit Gaming Background Music BY BackgroundMusicForVideos | game backgroundmusic (12/12)
            sound_file = os.path.dirname(__file__) + '/assets/sounds/music/game/8-bit-gaming-background-music-358443.wav' 
        case _:
            sound_file = None
    
    if id in(1, 2):
        game_volume = 0.5 # Sets Volume to 50% for Main Menu and Options Menu backgroundmusic
    else:
        game_volume = get_game_volume() # Gets the volume for in-game music from DB

    data, samplerate = soundfile.read(sound_file, dtype = "float32") # Loads an audio file from sound_file
    
    if data.ndim == 1: # Checks if the audio is mono
        data = data[:, numpy.newaxis] # converts it to stereo
    
    def callback(outdata, frames, time, status):
        global game_volume # Used to control playback volume
        chunk = data[callback.pos:callback.pos + frames] # Extracts the next block of audio samples to play
        if len(chunk) < frames: # Checks if the end of the audio file has been reached
            chunk = numpy.pad(chunk, ((0, frames - len(chunk)), (0, 0))) # Pads the remaining samples with silence so the buffer has the required size
            raise sounddevice.CallbackStop # Stops the audio stream after the last samples are played
        outdata[:] = chunk * game_volume # Writes the audio samples into the output buffer and scales the audio by game_volume to control loudness
        callback.pos += frames # Advances the playback position for the next callback

    callback.pos = 0 # Initializes the playback position at the start of the audio

    # Stops and closes any existing audio stream to avoid conflicts
    if stream is not None and stream.active:
        stream.stop()
        stream.close()

    stream = sounddevice.OutputStream(samplerate = samplerate, channels = data.shape[1], callback = callback) # Creates a new output audio stream
    stream.start() #Starts audio playback

def menu_bar(frame, disable_id = 0):
    menu_bar = tkinter.Menu(root, tearoff = 0) # Creates a menubar
    menu_bar.add_cascade(label = "Main Menu", command = lambda: (frame.grid_forget(), main_menu())) # Adds a menu item for going to the Main Menu
    menu_bar.add_cascade(label = "Options", command = lambda: (frame.grid_forget(), options())) # Adds a menu item for going to the Options Menu
    menu_bar.add_cascade(label = "Start new game", command = lambda: (frame.grid_forget(), start_new_game())) # Adds a menu item for starting a new game
    match disable_id:
        case 1:
            menu_bar.entryconfig("Main Menu", state = "disabled") # Disables the menu item 'Main Menu' if user is in Main Menu
        case 2:
            menu_bar.entryconfig("Options", state = "disabled") # Disables the menu item 'Options' if user is in Options Menu
        case _:
            pass # Default case for if user is in any other menu
    root.config(menu = menu_bar) # Shows menu_bar

def main_menu():
    # ---------------------- Main Menu ---------------------- #
    main_menu_frame = tkinter.Frame(root, background = "black")
    main_menu_frame.grid(row = 1, column = 0, sticky = "nsew") # Sets main_menu_frame to row one and column zero, stretchs it to stick to the left (west), right (east), 
                                                               # top (north) and bottom (south) sides of its cavity

    main_menu_title = tkinter.Text(main_menu_frame, background = "black", foreground = "white", border = 0, height = 4)
    main_menu_title.insert("1.0", chars = get_art(10)) # Gets main menu title art from DB
    main_menu_title.bindtags(("all")) # Makes text read-only
    main_menu_title.pack(padx = 167) # Displays Main Menu Title in the center

    new_game_button = tkinter.Button(main_menu_frame, background = "black", foreground = "white", text = "Start New Game", 
                                     command = lambda: (main_menu_frame.grid_forget(), start_new_game()))
    new_game_button.pack(pady = 13) # Shows button for starting a new game

    options_button = tkinter.Button(main_menu_frame, background = "black", foreground = "white", text = "Options", 
                                    command = lambda: (main_menu_frame.grid_forget(), options()))
    options_button.pack(pady = 10) # Shows button for the Options Menu

    Quit_button = tkinter.Button(main_menu_frame, background = "black", foreground = "white", text = "Quit Game", command = root.destroy)
    Quit_button.pack( pady = 13) # Shows button for quiting the game

    # ---------------------- Menu bar ---------------------- #

    menu_bar(main_menu_frame, 1) # Calls menu_bar() with arguments for disableing the 'Main Menu' menu item and the main_menu_frame

    # ---------------------- background music ---------------------- #

    play_backgroundmusic(1) # Plays main menu background music

def options():
    def add_new_word():
        # ---------------------- Function for Second Menu for adding word ---------------------- #
        def check_word(word):
            # ---------------------- Function for Third Menu for adding word ---------------------- #
            def add_to_db(word, hint):
                if hint == "" or len(word) < 2:
                    return # Ignore empty input and input is not a word
                
                new_word_question.pack_forget() # Removes new_word_question
                word_input_label.pack_forget() # Removes word_input_label
                hint_question.pack_forget() # Removes hint_question
                hint_input_field.pack_forget() # Removes hint_input_field
                add_button.pack_forget() # Removes add_button

                is_done = add_new_word_hint_to_db(word, hint) # execute add_new_word_hint_to_db() with arguments word, hint and get the flag is_done back
                if is_done:
                    status = "The word and hint was successfully added to the database." # status message if successfully added
                else:
                    status = "The word and hint was not successfully added to the database." # status message if not successfully added
                
                status_message = tkinter.Label(new_word_frame, background = "black", foreground = "white", text = status)
                status_message.pack(pady = 20) # Shows status message
                
                try_other_word_button = tkinter.Button(new_word_frame, background = "black", foreground = "white", text = "Try another word", 
                                                       command = lambda: (status_message.pack_forget(), try_other_word_button.pack_forget(), 
                                                                          options_button.pack_forget(), add_new_word()))
                try_other_word_button.pack(pady = 20) # Shows button for trying another word
                
                options_button = tkinter.Button(new_word_frame, background = "black", foreground = "white", text = "Back to Main Menu", 
                                                command = lambda: (new_word_frame.grid_forget(), options()))
                options_button.pack(pady = 20) # Shows button for going back to the Options Menu

            if word == "" or len(word) < 2:
                return # Ignore empty input and input is not a word
            
            check = check_word_in_db(word)
            if check is not None:
                new_word_question.pack_forget() # Removes new_word_question
                word_input_field.pack_forget() # Removes word_input_field
                check_button.pack_forget() # Removes check_button

                word_exists = tkinter.Label(new_word_frame, background = "black", foreground = "white", text = f"The  word '{word}' already exists in the database.")
                word_exists.pack(pady = 20) # Displays massage that word is already in DBS
                
                try_other_word_button = tkinter.Button(new_word_frame, background = "black", foreground = "white", text = "Try another word", 
                                                       command = lambda: (word_exists.pack_forget(), try_other_word_button.pack_forget(), 
                                                                          options_button.pack_forget(), add_new_word()))
                try_other_word_button.pack(pady = 20) # Shows button for trying another word
                
                options_button = tkinter.Button(new_word_frame, background = "black", foreground = "white", text = "Back to Main Menu", 
                                                command = lambda: (new_word_frame.grid_forget(), options()))
                options_button.pack(pady = 20) # Shows button for going back to the Options Menu
            
            elif check is None:
                word_input_field.pack_forget() # Removes word_input_field
                check_button.pack_forget() # Removes check_button

                word_input_label = tkinter.Label(new_word_frame, background = "black", foreground = "white", text = word)
                word_input_label.pack() # Displays the entered word

                hint_question = tkinter.Label(new_word_frame, background = "black", foreground = "white", text = "Please enter the hint for the new word you want to add:")
                hint_question.pack(pady = 20) # Displays question for the hint for the new word

                new_hint = tkinter.StringVar() # Sets input type to string
                hint_input_field = tkinter.Entry(new_word_frame, textvariable = new_hint, background = "black", foreground = "white", 
                                                 insertbackground = "white", width = 50, border = 0)
                hint_input_field.pack() # Shows input field for the hint for the new word
                hint_input_field.focus() # grabs focus so user can start giving input without clicking on hint_input_field

                add_button = tkinter.Button(new_word_frame, background = "black", foreground = "white", text = "Add to Database", 
                                            command = lambda: add_to_db(word, hint_input_field.get().strip()))
                add_button.pack(pady = 20) # Shows button for adding to the DBS

        # ---------------------- First Menu for adding word ---------------------- #
        new_word_frame = tkinter.Frame(root, background = "black")
        new_word_frame.grid(row = 1, column = 0, sticky = "nsew") # Sets new_word_frame to row one and column zero, stretchs it to stick to the left (west), 
                                                                  # right (east), top (north) and bottom (south) sides of its cavity
        
        new_word_question = tkinter.Label(new_word_frame, background = "black", foreground = "white", text = "Please enter the new word you want to add to the database:")
        new_word_question.pack(pady = 20) # Displays question for the new word

        new_word = tkinter.StringVar() # Sets input type to string
        word_input_field = tkinter.Entry(new_word_frame, textvariable = new_word, background = "black", foreground = "white", 
                                         insertbackground = "white", width = 50, border = 0)
        word_input_field.pack() # Shows input field for the new word
        word_input_field.focus() # grabs focus so user can start giving input without clicking on word_input_field

        check_button = tkinter.Button(new_word_frame, background = "black", foreground = "white", text = "Check if already in Database", 
                                      command = lambda: check_word(word_input_field.get().strip().lower()))
        check_button.pack(pady = 20) # Shows button for checking word in DB

        # ---------------------- Menu bar ---------------------- #

        menu_bar(new_word_frame) # Calls menu_bar() with the argument new_word_frame

    def music_menu():
        def set_volume(val):
            global game_volume
            game_volume = float(val) / 100.0 # allows for the changing in volume

        def play_selected_music():
            if not music_selection_lb.curselection():
                return # ignores button press if none is selected
            
            play_backgroundmusic(music_selection_lb.index(music_selection_lb.curselection()) + 3) # Plays selected Music
            slider.config(state = "normal", command = set_volume) # enables Slider and adds the function set_volume from slider
            save_volume_button.config(state = "normal") # enables save_volume_button
            stop_button.config(state = "normal") # enables stop_button

        def stop_selected_music():
            play_backgroundmusic(2) # Plays options menu background music
            slider.config(command = "") # Removes the function set_volume from slider 
            slider.set(get_game_volume() * 100) # Resets Slider
            slider.config(state = "disabled") # Disables Slider
            save_volume_button.config(state = "disabled") # Disables save_volume_button
            stop_button.config(state = "disabled") # Disables stop_button

        def save_music():
            if not music_selection_lb.curselection():
                return # ignores button press if none is selected
            
            set_game_music(music_selection_lb.index(music_selection_lb.curselection()) + 3) # Updates DB with id of the new in-game music

        # ---------------------- Music Menu ---------------------- #

        music_menu_frame = tkinter.Frame(root, background = "black")
        music_menu_frame.grid(row = 1, column = 0, sticky = "nsew") # Sets music_menu_frame to row one and column zero, stretchs it to stick to the left (west), 
                                                                    # right (east), top (north) and bottom (south) sides of its cavity

        # Make grid responsive
        music_menu_frame.grid_columnconfigure(0, weight = 1) # Left side expands
        music_menu_frame.grid_columnconfigure(1, weight = 1) # Right side expands

        # ---------------------- LEFT SIDE ---------------------- #

        left_frame = tkinter.Frame(music_menu_frame, background = "black")
        left_frame.grid(row = 0, column = 0, sticky = "nsew") # Sets left_frame to row zero and column zero, stretchs it to stick to the left (west), right (east), 
                                                              # top (north) and bottom (south) sides of its cavity

        music_selection_label = tkinter.Label(left_frame, text = "background music in-game", background = "black", foreground = "white")
        music_selection_label.grid(row = 0, column = 0) # Shows music_selection_label to row zero and column zero

        play_button = tkinter.Button(left_frame, text="play", background = "black", foreground = "white", command = play_selected_music)
        play_button.grid(row = 1, column = 0, pady = 15) # Shows play_button to row one and column zero

        stop_button = tkinter.Button(left_frame, text="Stop", background = "black", foreground = "white", command = stop_selected_music)
        stop_button.grid(row = 2, column = 0, pady = 10) # Shows stop_button to row two and column zero
        stop_button.config(state="disabled") # Disables stop_button

        save_song_button = tkinter.Button(left_frame, text = "Save selected as \nnew in-game music", background = "black", foreground = "white", command = save_music)
        save_song_button.grid(row = 3, column = 0, pady = 20) # Shows save_song_button to row three and column zero

        save_volume_button = tkinter.Button(left_frame, text = "Save Volume", background = "black", foreground = "white", 
                                            command = lambda: set_game_volume((game_volume * 100)))
        save_volume_button.grid(row = 4, column = 0) # Shows save_volume_button to row four and column zero
        save_volume_button.config(state = "disabled") # Disables save_volume_button

        # ---------------------- RIGHT SIDE ---------------------- #

        right_frame = tkinter.Frame(music_menu_frame, background = "black")
        right_frame.grid(row = 0, column = 1, sticky = "nsew") # Sets right_frame to row zero and column one, stretchs it to stick to the left (west), right (east), 
                                                               # top (north) and bottom (south) sides of its cavity

        music_selection_sb = tkinter.Scrollbar(right_frame, orient = "vertical")
        music_selection_sb.grid(row = 0, column = 1, sticky = "sn") # Sets music_selection_sb to row zero and column one, stretchs it to stick to the top (north) and 
                                                                    # bottom (south) sides of its cavity

        music_selection_lb = tkinter.Listbox(right_frame, height = 12, width = 70, background = "black", foreground = "white", yscrollcommand = music_selection_sb.set)
        music_selection_lb.grid(row = 0, column = 0, sticky = "sn") # Sets music_selection_lb to row zero and column zero, stretchs it to stick to the  top (north) and 
                                                                    # bottom (south) sides of its cavity

        music_selection_sb["command"] = music_selection_lb.yview # Enables music_selection_sb to control the vertical view of music_selection_lb

        # list of all titles an from who they are
        background_music = ["Energetic BGM BY Sekuora", "Party Game BGM BY Sekuora", "Julia BY Grand_Project", "Flat (8-bit Gaming Music) INSTRUMENTAL BY SoundUniverseStudio",
                "8bit short 04 _ 37sec Pixel Parade BY LoFi_Azuki_Latte", "8bit short 09 _ 44sec BY LoFi_Azuki_Latte", "8bit short 13 _ 36sec BY LoFi_Azuki_Latte",
                "8bit short 15 _ 29sec BY LoFi_Azuki_Latte", "ほのぼの ゆったりハッピーBGM BY Akiko_Shina", 
                "Byte Blast. 8 bit arcade music. Background music for video BY White_Records", "Video Game BY amanulqn"
        ]

        # for-loop to insert all titles an from who they are into listbox
        index = 0
        for s in background_music:
            music_selection_lb.insert(index, s) # Insert title an from who they are into music_selection_lb
            index += 1
        
        slider = tkinter.Scale(right_frame, from_ = 0, to = 100, orient = "horizontal",length = 440, background = "black", foreground = "white", border = 0)
        slider.set(get_game_volume() * 100) # Sets Slider to the Volume of the in-game music
        slider.config(state = "disabled")  # Disables Slider
        slider.grid(row = 1, column = 0, columnspan = 2) # Shows Slider to row one and column zero with a columnspan of two because of listbox and scrollbar in row zero

        # ---------------------- Menu bar ---------------------- #

        menu_bar(music_menu_frame) # Calls menu_bar() with the argument music_menu_frame

    # ---------------------- Options Menu ---------------------- #
    options_frame = tkinter.Frame(root, background = "black")
    options_frame.grid(row = 1, column = 0, sticky = "nsew") # Sets main_menu_frame to row one and column zero, stretchs it to stick to the left (west), right (east), 
                                                             # top (north) and bottom (south) sides of its cavity

    options_title = tkinter.Text(options_frame, background = "black", foreground = "white", border = 0, height = 4)
    options_title.insert("1.0", chars = get_art(11)) # Gets options title art from DB
    options_title.bindtags(("all")) # Makes text read-only
    options_title.pack(padx = 203) # Displays Options Title in the center

    add_word_button = tkinter.Button(options_frame, background = "black", foreground = "white", text = "Add new Word", 
                                     command = lambda: (options_frame.grid_forget(), add_new_word()))
    add_word_button.pack(pady = 10) # Shows button for going to the Menu for adding a new Word

    music_menu_button = tkinter.Button(options_frame, background = "black", foreground = "white", text = "In-game music", 
                                       command = lambda: (options_frame.grid_forget(), music_menu()))
    music_menu_button.pack(pady = 10) # Shows button for going to the Menu for changing the in-game music and the volume

    main_menu_button = tkinter.Button(options_frame, background = "black", foreground = "white", text = "Back to Main Menu", 
                                      command = lambda: (options_frame.grid_forget(), main_menu()))
    main_menu_button.pack(pady = 10) # Shows button for going back to Main Menu
    
    # ---------------------- Menu bar ---------------------- #

    menu_bar(options_frame, 2) # Calls menu_bar() with arguments for disableing the 'Options' menu item and the options_frame

    # ---------------------- background music ---------------------- #

    play_backgroundmusic(2) # Plays options menu background music

def start_new_game():
    def new_window_x_y(new_width, new_height):
        root_x = root.winfo_x() # Gets x info of root window
        root_y = root.winfo_y() # Gets y info of root window
        root_width = root.winfo_width() # Gets width info of root window
        root_height = root.winfo_height() # Gets height info of root window
        
        new_x = (root_x + root_width // 2) - new_width // 2 # Creates x for the new window
        new_y = (root_y + root_height // 2) - new_height // 2 # Creates y for the new window
        return new_x, new_y # Returns the new x, y for the new window
    
    def get_guessed_word():
        return guessed_word # Returns the current state of the guessed word

    def get_available_letters():
        return " ".join(available_letters) # Converts the list of available letters into a spaced string

    def get_guessed_letters():
        return " ".join(guessed_letters) # Converts the list of guessed letters into a spaced string
    
    def open_hint_window(hint):
        def clear_and_destroy():
            nonlocal hint_window
            hint_window = None # Clears reference after window is closed
            hint_window.destroy() # Closes the window

        def get_hint(): # Inner function that shows the actual hint
            yes_button.pack_forget() # Removes the YES button
            no_button.pack_forget() # Removes the NO button
            tkinter.Label(hint_window, background = "black", foreground = "white", text = hint).pack(pady = 20) # Displays the hint text
            tkinter.Button(hint_window, background = "black", foreground = "white", text = "Continue", 
                           command = hint_window.destroy).pack(pady = 20) # Adds button to close hint window

        x, y = new_window_x_y(300, 200) # Calls new_window_x_y() to get the x and y to open window in center of the previous window

        hint_window = tkinter.Toplevel(root) # Creates a popup window for a hint
        hint_window.title("Hint") # Gives the window the title 'Hint'
        hint_window.geometry(f"300x200+{x}+{y}") # Sets the window width to 300px and height to 200px and window shows up in center of the previous window
        hint_window.resizable(False, False) # deactivates resizable of window
        hint_window.configure(background = "black") # Sets background of window to black
        hint_window.iconbitmap(os.path.dirname(__file__) + '/assets/images/hangman-game.ico') # Set icon of the window to hangman icon

        tkinter.Label(hint_window, background = "black", foreground = "white", text = "Do you want a Hint?").pack(pady = 20) # Displays the question
        yes_button = tkinter.Button(hint_window, background = "black", foreground = "white", text = "YES", command = get_hint)
        yes_button.pack(pady = 20) # YES button that calls get_hint()
        no_button = tkinter.Button(hint_window, background = "black", foreground = "white", text = "NO", command = hint_window.destroy)
        no_button.pack(pady = 20) # NO button to close the window

        hint_window.bind_all("<Key>", lambda e: "break") # Block all keyboard input

        hint_window.transient(root) # Attach to parent window
        hint_window.grab_set() # Makes popup modal (blocks main window)
        hint_window.focus_force() # Forces keyboard focus to popup
        
        hint_window.bind("WM_DELETE_WINDOW", clear_and_destroy) # Clears ref on close

        root.wait_window(hint_window)  # makes the parent wait

        hint_window.unbind_all("<Key>")# Restore keyboard after popup closes

    def open_gameover_window():
        nonlocal gameover_window # Keeps reference so window doesn't duplicate

        def clear_and_destroy():
            nonlocal gameover_window
            gameover_window = None # Clears reference after window is closed
            gameover_window.destroy() # Closes the window

        if gameover_window is not None and gameover_window.winfo_exists():
            gameover_window.lift() # If already open, bring to front
            return # open_gameover_window() ends and gives nothing back

        x, y = new_window_x_y(300, 200) # Calls new_window_x_y() to get the x and y to open window in center of the previous window

        gameover_window = tkinter.Toplevel(root) # Creates GAMEOVER popup window
        gameover_window.title("GAMEOVER") # Gives the window the title 'GAMEOVER'
        gameover_window.geometry(f"300x200+{x}+{y}") # Sets the window width to 300px and height to 200px and window shows up in center of the previous window
        gameover_window.resizable(False, False) # deactivates resizable of window
        gameover_window.configure(background = "black") # Sets background of window to black
        gameover_window.iconbitmap(os.path.dirname(__file__) + '/assets/images/hangman-game.ico') # Set icon of the window to hangman icon

        tkinter.Label(gameover_window, background = "black", foreground = "white", 
                    text = f"GAMEOVER\nSorry, you ran out of tries.\nThe word was {hidden_word}.\nDo You want to play again?").pack(pady = 13) # Displays gameover message
        tkinter.Button(gameover_window, background = "black", foreground = "white", text = "YES", 
                       command = lambda: (start_new_game(), gameover_window.unbind_all("<Key>"), gameover_window.destroy())).pack(pady = 13) # YES button for satrting a new game
        tkinter.Button(gameover_window, background = "black", foreground = "white", text = "NO", command = root.destroy).pack(pady = 13) # NO button for exiting the program
        
        play_soundeffect(1) # plays soundeffect for game over

        gameover_window.bind_all("<Key>", lambda e: "break") # Block all keyboard input

        gameover_window.transient(root) # Attach to parent window
        gameover_window.grab_set() # Makes popup modal (blocks main window)
        gameover_window.focus_force() # Forces keyboard focus to popup
        
        gameover_window.bind("WM_DELETE_WINDOW", clear_and_destroy) # Clears ref on close

        root.wait_window(gameover_window)  # makes the parent wait

    def open_win_window():
        nonlocal win_window # Keeps reference so window doesn't duplicate

        def clear_and_destroy():
            nonlocal win_window
            win_window = None # Clears reference after window is closed
            win_window.destroy() # Closes the window

        if win_window is not None and win_window.winfo_exists():
            win_window.lift() # If already open, bring to front
            return # open_win_window() ends and gives nothing back
        
        x, y = new_window_x_y(300, 200) # Calls new_window_x_y() to get the x and y to open window in center of the previous window

        win_window = tkinter.Toplevel(root) # Creates WIN popup window
        win_window.title("WIN") # Gives the window the title 'WIN'
        win_window.geometry(f"300x200+{x}+{y}") # Sets the window width to 300px and height to 200px and window shows up in center of the previous window
        win_window.resizable(False, False) # deactivates resizable of window
        win_window.configure(background = "black") # Sets background of window to black
        win_window.iconbitmap(os.path.dirname(__file__) + '/assets/images/hangman-game.ico') # Set icon of the window to hangman icon

        tkinter.Label(win_window, background = "black", foreground = "white", text = "Congratulation you won!\nDo You want to play again?").pack(pady = 20) # Displays win message
        tkinter.Button(win_window, background = "black", foreground = "white", text = "YES", 
                       command = lambda: (start_new_game(), win_window.unbind_all("<Key>"), win_window.destroy())).pack(pady = 15) # YES button for satrting a new game
        tkinter.Button(win_window, background = "black", foreground = "white", text = "NO", command = root.destroy).pack(pady = 15) # NO button for exiting the program

        play_soundeffect(2) # plays soundeffect for win

        win_window.bind_all("<Key>", lambda e: "break") # Block all keyboard input

        win_window.transient(root) # Attach to parent window
        win_window.grab_set() # Makes popup modal (blocks main window)
        win_window.focus_force() # Forces keyboard focus to popup
        
        win_window.bind("WM_DELETE_WINDOW", clear_and_destroy) # Clears ref on close

        root.wait_window(win_window)  # makes the parent wait

    def open_already_guessed_window(letter): # parameter 'letter' for showing the user inputed letter
        nonlocal already_guessed_window # Keeps reference so window doesn't duplicate

        if already_guessed_window is not None and already_guessed_window.winfo_exists():
            already_guessed_window.lift() # If already open, bring to front
            return # open_already_guessed_window() ends and gives nothing back
        
        x, y = new_window_x_y(200, 100) # Calls new_window_x_y() to get the x and y to open window in center of the previous window
        
        already_guessed_window = tkinter.Toplevel(root) # Creates popup window for if letter is already used once
        already_guessed_window.title("") # makes it so that no title is shown
        already_guessed_window.geometry(f"200x100+{x}+{y}") # Sets the window width to 200px and height to 100px and window shows up in center of the previous window
        already_guessed_window.resizable(False, False) # deactivates resizable of window
        already_guessed_window.configure(background = "black") # Sets background of window to black
        already_guessed_window.iconbitmap(os.path.dirname(__file__) + '/assets/images/hangman-game.ico') # Set icon of the window to hangman icon

        tkinter.Label(already_guessed_window, background = "black", foreground = "white", text = f"You already guessed the letter {letter}.").pack(pady = 35) # Shows message

        already_guessed_window.bind_all("<Key>", lambda e: "break") # Block all keyboard input

        already_guessed_window.transient(root) # Attach to parent window
        already_guessed_window.grab_set() # Makes popup modal (blocks main window)
        already_guessed_window.after(2000, already_guessed_window.destroy) # Auto close after 2 sec
        already_guessed_window.focus_force() # Forces keyboard focus to popup

        root.wait_window(already_guessed_window)  # makes the parent wait

        already_guessed_window.unbind_all("<Key>") # Restore keyboard after popup closes

    def game_logic(event):
        nonlocal tries, guessed_word, hidden_word, hint_asked
        guess = input_field.get().strip().lower() # Reads user input
        
        if guess == "":
            return # Ignore empty input
        if len(guess) == 1: # Player entered a letter
            already_guessed = False # Sets flag to False

            # Iterates through letter list to check if letter was guessed before
            for x in range(1,27):
                # Sets letter to uppercase
                if x == 1 or x == 14:
                    compare = "\n" + guess.upper() # Handles newline formatting for 'A' and 'N'
                else:
                    compare = guess.upper()

                if guessed_letters[x] == compare: # If already guessed
                    already_guessed = True # Sets flag to True
                    open_already_guessed_window(guess) # calls the function open_already_guessed_window() with the argument guess which is the letter the user inputed
                    break # Ends loop
                elif available_letters[x] == compare: # Moves letter from available to guessed
                    if x == 1 or x == 14:
                        available_letters[x] = "\n " # Handles newline formatting for 'A' and 'N'
                    else:
                        available_letters[x] = " "
                    guessed_letters[x] = compare 
                    break # Ends loop

            if not already_guessed: # Looks if flag for if the letter was guessed before is False
                if guess in hidden_word: # Looks if letter guessed is in hidden_word
                    # Goes through hidden_word to place all instances of letter in guessed_word at the right places
                    for index in range(len(hidden_word)):
                        if hidden_word[index] == guess:
                            guessed_word = guessed_word[:index] + guess + guessed_word[index + 1:]
                    play_soundeffect(3) # Plays soundeffect for correct guess
                else:
                    tries += 1 # Wrong guess increases tries counter
                    ascii_art = get_art(tries + 1) # Gets next hangman art from DB
                    art.delete("1.0", tkinter.END) # Deletes previous hangman art
                    art.insert("1.0", chars = ascii_art) # Displays next hangman art
                    play_soundeffect(4) # Plays soundeffect for wrong guess

        else: # Player entered a full word
            if guess == hidden_word:
                guessed_word = guess # Word is guessed correctly
                play_soundeffect(3) # Plays soundeffect for correct guess
            else:
                tries += 1 # Wrong word increases tries counter
                ascii_art = get_art(tries + 1) # Gets next hangman art from DB
                art.delete("1.0", tkinter.END) # Deletes previous hangman art
                art.insert("1.0", chars = ascii_art) # Displays next hangman art
                play_soundeffect(4) # Plays soundeffect for wrong guess
        
        # Update displayed information
        word_to_guess.config(text = guessed_word) # Displays new state of guessed word
        available_letters_box.delete("1.0", tkinter.END) # Deletes previous available letters
        guessed_letters_box.delete("1.0", tkinter.END) # Deletes previous guessed letters
        available_letters_box.insert("1.0", get_available_letters()) # Displays new available letters
        guessed_letters_box.insert("1.0", get_guessed_letters()) # Displays new guessed letters
        input_field.delete(0, tkinter.END) # Clears input_field
       
        # Win condition
        if guessed_word == hidden_word:
            open_win_window()
        # Hint trigger
        elif tries == 2 and not hint_asked:
            open_hint_window(hint)
            hint_asked = True # Set flag to true so that hint window is only opened once
        # Lose condition
        elif tries == 7:
            open_gameover_window()

    hidden_word, hint = get_hidden_word_hint() # Fetch new word + hint from DB
    tries = 0 # Reset number of wrong tries
    guessed_word = ["_" for _ in hidden_word] # Creates "_" placeholders
    guessed_word = "".join(guessed_word) # Turns list into string
    available_letters = get_start_letters(1) # Loads available letters from DB
    guessed_letters = get_start_letters(2) # Loads empty guessed letters
    hint_asked = False # Hint not yet shown
    # Popup references
    already_guessed_window = None
    win_window = None
    gameover_window = None

    # ---------------------- Main Content Frame ---------------------- #

    content_frame = tkinter.Frame(root, background = "black")
    content_frame.grid(row = 1, column = 0, sticky = "nsew") # Sets content_frame to row one and column zero, stretchs it to stick to the left (west), right (east), 
                                                             # top (north) and bottom (south) sides of its cavity

    # Make grid responsive
    content_frame.grid_columnconfigure(0, weight = 1) # Left side expands
    content_frame.grid_columnconfigure(1, weight = 1) # Right side expands

    # ---------------------- LEFT SIDE ---------------------- #

    game_box = tkinter.Frame(content_frame, background = "black")
    game_box.grid(row = 0, column = 0, sticky = "nsew") # Sets game_box to row zero and column zero, stretchs it to stick to the left (west), right (east), 
                                                        # top (north) and bottom (south) sides of its cavity

    # ASCII ART
    art = tkinter.Text(game_box, background = "black", foreground = "white", border = 0, height = 11) # Sets height so rest is also visible
    art.insert("1.0", chars = get_art(1)) # Displays initial hangman state
    art.bindtags(("all")) # Makes it read-only
    art.grid(row = 0, column = 0, sticky = "nw") # Sets art to row zero and column zero, stretchs it to stick to the left (west) and top (north) sides of its cavity

    # WORD-TO-GUESS
    word_to_guess = tkinter.Label(game_box, text = get_guessed_word(), background = "black", foreground = "white", 
                                  anchor = "w") # Displays guessed_word with it anchored to the left (west) side of its cavity
    word_to_guess.grid(row = 1, column = 0, sticky = "nw") # Sets word_to_guess to row one and column zero, stretchs it to stick to the left (west) 
                                                           # and top (north) sides of its cavity

    # ---------------------- RIGHT SIDE ---------------------- #

    stats_box = tkinter.Frame(content_frame, background = "black")
    stats_box.grid(row = 0, column = 1, sticky = "nsew") # Sets content_frame to row zero and column one, stretchs it to stick to the left (west), right (east), 
                                                         # top (north) and bottom (south) sides of its cavity

    available_letters_box = tkinter.Text(stats_box, background = "black", foreground = "white", border = 0, height = 7) # Sets height so rest is also visible
    available_letters_box.insert("1.0", get_available_letters()) # Shows available letters
    available_letters_box.bindtags(("all")) # Makes it read-only
    available_letters_box.grid(row = 0, column = 0, sticky = "nw") # Sets available_letters_box to row zero and column zero, stretchs it to stick to the left (west) and 
                                                                   # top (north) sides of its cavity

    guessed_letters_box = tkinter.Text(stats_box, background = "black", foreground = "white", border = 0)
    guessed_letters_box.insert("1.0", get_guessed_letters()) # Shows guessed letters
    guessed_letters_box.bindtags(("all")) # Makes it read-only
    guessed_letters_box.grid(row = 1, column = 0, sticky = "nw") # Sets guessed_letters_box to row one and column zero, stretchs it to stick to the left (west) and 
                                                                 # top (north) sides of its cavity

    # ---------------------- User Input ---------------------- #

    input_frame = tkinter.Frame(root, background = "black", height = 45)
    input_frame.grid(row = 2, column = 0, sticky = "ew") # Sets input_frame to row two and column zero, stretchs it to stick to the left (west) and 
                                                         # right (east) sides of its cavity
    input_frame.pack_propagate(False)

    input_frame.grid_columnconfigure(0, weight = 0) # The label will not be stretched
    input_frame.grid_columnconfigure(1, weight = 1) # allows Entry to expand

    input_label = tkinter.Label(input_frame, text = "Please enter a letter or word:", background = "black", foreground = "white")
    input_label.grid(row = 0, column = 0, sticky = "w") # Sets input_label to row zero and column zero, stretchs it to stick to the left (west) side of its cavity

    player_input = tkinter.StringVar() # Sets input type to string
    input_field = tkinter.Entry(input_frame, textvariable = player_input, background = "black", foreground = "white", insertbackground = "white", border = 0)
    input_field.grid(row = 0, column = 1, sticky = "ew") # Sets input_field to row zero and column one, stretchs it to stick to the left (west) and 
                                                         # right (east) sides of its cavity
    input_field.focus() # grabs focus so user can start giving input without clicking on input_field

    input_field.bind('<Return>', game_logic) # When user presses Enter execute game_logic()

    # ---------------------- Menu bar ---------------------- #

    menu_bar(input_frame) # Calls menu_bar() with the argument input_frame

    # ---------------------- background music ---------------------- #

    play_backgroundmusic(get_game_music()) # Plays in-game background music with id from Db

# ---------------------- Root Window ---------------------- #

root = tkinter.Tk() # Creates root window
root.title("Hangman") # Gives the window the title 'Hangman'
root.geometry("650x350") # Sets the window width to 650px and height to 350px
root.resizable(False, False) # deactivates resizable of window
root.configure(background = "black") # Sets background of window to black
root.iconbitmap(os.path.dirname(__file__) + '/assets/images/hangman-game.ico') # Set icon of the window to hangman icon

root.grid_rowconfigure(1, weight = 1) # Makes content row expand
root.grid_columnconfigure(0, weight = 1) # Makes content column expand

# ---------------------- Title Frame ---------------------- #

title_frame = tkinter.Frame(root, background = "black")
title_frame.grid(row = 0, column = 0, sticky = "ew") # Sets title_frame to row zero and column zero, stretchs it to stick to the left (west) and 
                                                     # right (east) sides of its cavity

title_box = tkinter.Text(title_frame, background = "black", foreground = "white", height = 7, border = 0) # Sets height so rest is also visible
title_box.insert("1.0", chars = get_art(9)) # Inserts title ASCII art
title_box.bindtags(("all")) # Makes text read-only
title_box.pack() # Puts title_box into title_frame

# ---------------------- Code that is executed by programm start ---------------------- #

main_menu() # Calls the function main_menu()

# ---------------------- Run UI ---------------------- #

root.mainloop() # Starts the GUI loop
