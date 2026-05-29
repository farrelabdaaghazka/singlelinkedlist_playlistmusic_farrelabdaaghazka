# Define a Song class to represent a single song in the playlist
class Song:
    def __init__(self, song_id, title, artist):
        self.id = song_id
        self.title = title
        self.artist = artist
        self.next = None

# Define a Playlist class to represent the playlist
class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None

    # Prepend - 0(1)
    def Prepend(self, song_id, title, artist):
        new_node = Song(song_id, title, artist)
        new_node.next = self.head
        self.head = new_node
        if self.tail is None:
            self.tail = new_node

    # Append
    def Append(self, id_lagu, title, artist):
        new_node = Song(id_lagu, title, artist)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        # Tail Pointer - 0(1)
        self.tail.next = new_node
        self.tail = new_node

    # Traversal - 0(n)
    """
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node
        self.tail = new_node
    """

    # Search Song by ID - O(n)
    def search_by_id(self, target_id):
        current = self.head
        while current is not None:
            if current.id == target_id:
                return f"Ditemukan: {current.title} - {current.artist}"
            current = current.next
        return "ID tidak ditemukan"

    # Delete Song by ID - O(n)
    def delete_by_id(self, target_id):
        if self.head is None: return
        # Delete head
        if self.head.id == target_id:
            self.head = self.head.next
            return

        # Traversal untuk mencari node sebelum target
        current = self.head
        while current.next is not None and current.next.id != target_id:
            current = current.next

        # Jika target ditemukan, lompati node tersebut (relinking)
        if current.next is not None:
            if current.next == self.tail:  # jika yang dihapus adalah tail
                self.tail = current
            current.next = current.next.next

    # Display Playlist - O(n)
    def display_playlist(self):
        current = self.head
        print("DAFTAR PUTAR")
        while current is not None:
            print(f"ID: {current.id} | {current.title} - {current.artist}", end=" -> ")
            current = current.next
        print("Null")

    # Menghitung jumlah node - O(n)
    def count_songs(self):
        count = 0
        current = self.head
        while current is not None:
            count += 1
            current = current.next
        return count
