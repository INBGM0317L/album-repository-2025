from abc import ABC, abstractmethod

from model import Album


class Queries(ABC):
    """
    Defines exercises.
    """

    @abstractmethod
    def get_count_of_visibility(self, visibility: Album.Visibility) -> int:
        """
        Visszaadja azt, hogy hány album rendelkezik a paraméterként megkapott láthatósággal.

        :param visibility: a láthatóság
        :return: a darabszám
        """

    @abstractmethod
    def order_by_images_asc_title_asc(self) -> list[Album]:
        """
        Visszaadja az eredeti lista egy, a következő szempontok szerint rendezett másolatát:

        * a képek száma szerint növekvő sorrend
        * az album neve szerint növekvő sorrend

        :return: a rendezett lista
        """

    @abstractmethod
    def get_counts_by_visibilities(self) -> dict[Album.Visibility, int]:
        """
        Visszaad egy olyan szótárat, mely láthatóságonként tartalmazza az albumok darabszámát.

        :return: a szótár
        """

    @abstractmethod
    def get_album_with_greatest_amount_of_pixels(self) -> Album:
        """
        Visszaadja azt az albumot, amelyben a legtöbb pixel található (egy kép pixeleinek a száma a kép szélessége szorozva a magasságával).

        Ha több ilyen album is lenne, akkor a legelsőt adja vissza.

        :return: az album
        """

    @abstractmethod
    def get_first_album_in_alphabet_by_visibility(self, visibility: Album.Visibility) -> Album:
        """
        Visszaadja azt az albumot, melynek neve a legutolsó az ábácébén a megadott láthatósággal rendelkezők közül.

        Egy beszédes üzenetű `AssertionError` kivételt dob, ha egyetlen album sem rendelkezik a megadott láthatósággal.

        :return: az album
        """
