import random                       # we need random for shuffling and picking random songs
from collections import deque        # deque is imported to implement a queue for upcoming songs


library = [
    {"title": "Dushman Hereko Herai", "artist": "Durgesh Thapa", "length": "4:12"},
    {"title": "Amsterdam", "artist": "Jamesy", "length": "4:05"},
    {"title": "Chaari Jelai Ma", "artist": "Bishnu Majhi", "length": "2:58"},
    {"title": "Solti Bazar", "artist": "Nischal Dawadi, Shanti Shree Pariyar", "length": "3:44"},
    {"title": "Sali Mann Paryo", "artist": "Kali Prasad Baskota, Asmita Adhikari", "length": "3:27"},
]

# show all songs available in the library
def list_library():
    if not library:                                  # if library is empty
        print("Library is empty.")                   # inform user
        return                                       # stop function
    print("\n--- Library ---")                       # heading
    for i, song in enumerate(library):               # loop with index
        print(f"{i}: {song['title']} - {song['artist']} ({song['length']})")  # show song

# add a new song to the library (entered by user)
def add_song_to_library():
    title = input("Title: ").strip()                 # ask for title
    artist = input("Artist: ").strip()               # ask for artist
    length = input("Length (m:ss): ").strip()        # ask for length
    if title and artist and length:                  # check none are empty
        library.append({"title": title, "artist": artist, "length": length}) # add to list
        print("Added to library!")                   # confirm
    else:
        print("Missing info, not added.")            # if something was missing

# filter songs in library by artist name
def filter_by_artist():
    artist = input("Enter artist name to filter: ").strip()   # ask user
    found = [s for s in library if artist.lower() in s["artist"].lower()]  # list comprehension
    if found:                                                 # if we got matches
        print("\nSongs by", artist)
        for s in found:                                       # loop over matches
            print(f"- {s['title']} ({s['length']})")          # print details
    else:
        print("No songs found for that artist.")              # nothing found

# ----------------- RECURSION -----------------
# recursive shuffle function to randomize song order
def recursive_shuffle(items):
    n = len(items)                                            # get length
    if n <= 1:                                                # base case
        return items
    j = random.randint(0, n - 1)                              # pick random index
    items[j], items[n - 1] = items[n - 1], items[j]           # swap with last element
    items[:n-1] = recursive_shuffle(items[:n-1])              # recurse on rest
    return items                                              # return shuffled list

# ----------------- LINKED LIST PLAYLIST -----------------
# each song in the playlist is wrapped in a SongNode
class SongNode:
    def __init__(self, song):
        self.song = song          # actual song (dictionary)
        self.next = None          # link to next node
        self.prev = None          # link to previous node

# Playlist implemented as a doubly linked list
class Playlist:
    def __init__(self, name="My Playlist"):
        self.name = name          # playlist name
        self.head = None          # first song node
        self.tail = None          # last song node
        self.current = None       # currently selected song node

    def is_empty(self):
        return self.head is None  # playlist empty if no head

    def append(self, song):
        node = SongNode(song)     # wrap song in node
        if self.is_empty():       # if playlist is empty
            self.head = self.tail = self.current = node   # set as only node
        else:                     # otherwise link at the end
            self.tail.next = node
            node.prev = self.tail
            self.tail = node

    def show(self):
        print(f"\n--- Playlist: {self.name} ---")
        if self.is_empty():       # if nothing inside
            print("(empty)")
            return
        cur, i = self.head, 0     # start at head
        while cur:                # loop until end
            marker = " <= current" if cur is self.current else ""  # mark currently selected
            s = cur.song
            print(f"{i}: {s['title']} - {s['artist']} ({s['length']}){marker}")
            cur = cur.next        # move forward
            i += 1

    def play_current(self):
        if self.current:          # if a current node exists
            s = self.current.song
            print(f"Now Playing: {s['title']} - {s['artist']} ({s['length']})")
            recently_played.append(s)   # push onto stack
        else:
            print("Playlist is empty.")

    def play_random(self):
        if self.is_empty():
            print("Playlist is empty.")
            return
        songs, cur = [], self.head          # collect all nodes
        while cur:
            songs.append(cur)
            cur = cur.next
        self.current = random.choice(songs) # pick random node
        self.play_current()

    def next_song(self):
        if self.current and self.current.next:   # if there is a next node
            self.current = self.current.next
            self.play_current()
        else:
            print("End of playlist.")            # already at last

    def prev_song(self):
        if self.current and self.current.prev:   # if there is a previous node
            self.current = self.current.prev
            self.play_current()
        else:
            print("Start of playlist.")          # already at first

    def delete_by_index(self, index):
        if self.is_empty():
            print("Playlist is empty.")
            return
        cur, i = self.head, 0
        while cur and i < index:                 # traverse until index
            cur = cur.next
            i += 1
        if cur is None:                          # index too large
            print("Index out of range.")
            return
        if cur.prev: cur.prev.next = cur.next    # bypass current
        else: self.head = cur.next
        if cur.next: cur.next.prev = cur.prev
        else: self.tail = cur.prev
        if self.current is cur:                  # adjust current pointer
            self.current = cur.next if cur.next else cur.prev
        print(f"Deleted: {cur.song['title']}")

    def to_list(self):
        result, cur = [], self.head
        while cur:
            result.append(cur.song)              # collect songs
            cur = cur.next
        return result

    def rebuild_from_list(self, songs):
        self.head = self.tail = self.current = None
        for s in songs:
            self.append(s)                       # rebuild node by node

# ----------------- STACK (Recently Played) -----------------
recently_played = []    # normal Python list used as stack

def show_recently_played():
    print("\n--- Recently Played (Stack) ---")
    if not recently_played:
        print("(empty)")
        return
    for i, song in enumerate(reversed(recently_played), 1):   # reversed to show LIFO
        print(f"{i}. {song['title']} - {song['artist']}")

def undo_last_play():
    if recently_played:                       # if stack not empty
        last = recently_played.pop()          # pop top element
        print(f"Undo: Removed '{last['title']}' from recently played.")
    else:
        print("Nothing to undo.")

# ----------------- QUEUE (Upcoming Songs) -----------------
upcoming_songs = deque()   # deque object will behave as queue

def enqueue_upcoming():
    list_library()                                # show songs
    idx = input("Enter index of song to enqueue: ").strip()
    if idx.isdigit():
        i = int(idx)
        if 0 <= i < len(library):                 # valid index
            upcoming_songs.append(library[i])     # enqueue
            print(f"Enqueued: {library[i]['title']}")
        else:
            print("Index out of range.")
    else:
        print("Invalid input.")

def dequeue_upcoming():
    if upcoming_songs:                            # if queue not empty
        song = upcoming_songs.popleft()           # dequeue (FIFO)
        print(f"Dequeued and playing: {song['title']} - {song['artist']}")
        recently_played.append(song)              # push onto stack also
    else:
        print("Queue is empty.")

def show_queue():
    print("\n--- Upcoming Songs (Queue) ---")
    if not upcoming_songs:
        print("(empty)")
        return
    for i, s in enumerate(upcoming_songs, 1):
        print(f"{i}. {s['title']} - {s['artist']}")

# ----------------- MENU -----------------
playlist = Playlist()   # global playlist object

def main_menu():
    while True:
        # display the menu each loop
        print("\n=== Music Playlist Manager ===")
        print("1) Show library")
        print("2) Filter library by artist")
        print("3) Add new song to library")
        print("4) Show playlist")
        print("5) Build playlist (from library indexes)")
        print("6) Play current")
        print("7) Next song")
        print("8) Previous song")
        print("9) Play random song")
        print("10) Delete song by index")
        print("11) Recursive shuffle playlist")
        print("12) Show recently played (stack)")
        print("13) Undo last play (stack pop)")
        print("14) Enqueue upcoming song (queue)")
        print("15) Dequeue next song (queue)")
        print("16) Show queue")
        print("0) Quit")

        choice = input("Choose: ").strip()        # take user choice

        if choice == "1": list_library()
        elif choice == "2": filter_by_artist()
        elif choice == "3": add_song_to_library()
        elif choice == "4": playlist.show()
        elif choice == "5": 
            list_library()
            idxs = input("Indexes (comma separated): ").split(",")
            for p in idxs:
                if p.strip().isdigit():
                    i = int(p.strip())
                    if 0 <= i < len(library):
                        playlist.append(library[i])
            print("Playlist built.")
        elif choice == "6": playlist.play_current()
        elif choice == "7": playlist.next_song()
        elif choice == "8": playlist.prev_song()
        elif choice == "9": playlist.play_random()
        elif choice == "10":
            idx = input("Enter index to delete: ").strip()
            if idx.isdigit(): playlist.delete_by_index(int(idx))
        elif choice == "11":
            songs = playlist.to_list()
            recursive_shuffle(songs)
            playlist.rebuild_from_list(songs)
            print("Playlist shuffled recursively.")
        elif choice == "12": show_recently_played()
        elif choice == "13": undo_last_play()
        elif choice == "14": enqueue_upcoming()
        elif choice == "15": dequeue_upcoming()
        elif choice == "16": show_queue()
        elif choice == "0": break                 # exit loop and program
        else: print("Invalid choice.")            # wrong input

if __name__ == "__main__":
    print("Tip: Build playlist first (option 5).")
    main_menu()                                   # start program loop
