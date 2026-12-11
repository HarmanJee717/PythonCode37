
class ArtGallery:

    def __init__(self, name, city):
        self.name = name
        self.city = city
        self.artworks = []
        print("Gallery is open!")

    def add_artwork(self, title):
        if title == "":
            print("Title cannot be empty.")
        else:
            self.artworks.append(title)
            print("Artwork added!")

    def remove_artwork(self, title):
        if title in self.artworks:
            self.artworks.remove(title)
            print("Artwork removed!")
        else:
            print("Artwork not found.")

    def show(self):
        print(self.artworks)

        


gallery = ArtGallery("Little Brushes Gallery", "Portland")

while True:
    print("\n1. Add")
    print("2. Remove")
    print("3. Show")
    print("4. Close")

    choice = input("Choose: ")

    if choice == "1":
        title = input("Enter artwork name: ")
        gallery.add_artwork(title)

    elif choice == "2":
        title = input("Enter artwork name: ")
        gallery.remove_artwork(title)

    elif choice == "3":
        gallery.show()

    elif choice == "4":
        del gallery
        break

    else:
        print("Invalid choice!")
