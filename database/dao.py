from database.DB_connect import DBConnect
from model.album import Album
from model.connections import Connections

class DAO:

    @staticmethod
    def get_album(durata):
        conn = DBConnect.get_connection()
        if conn is None:
            print("Errore di connessione al database")
            return None

        result = []
        cursor = conn.cursor(dictionary=True)
        query = """ SELECT T.album_id, A.title, sum(T.milliseconds) as durata_totale 
                    FROM track T, album A
                    WHERE T.album_id = A.id 
                    GROUP BY T.album_id, A.title 
                    HAVING durata_totale > %s"""
        try:
            cursor.execute(query, (durata * 60000,))    # Traduco da millisecondi a minuti

            for row in cursor:
                duratatotale = float(row["durata_totale"]) / 60000
                album = Album(
                    id=row["album_id"],     # Non mettere qui il T., A. ... ma direttamente il nome
                    title=row["title"],
                    durata_totale=duratatotale,
                )
                result.append(album)

        except Exception as e:
                print(f"Errore query metodo_modello: {e}")
                result = None

        finally:
            cursor.close()
            conn.close()
        return result


    @staticmethod
    def get_connections():
        conn = DBConnect.get_connection()
        if conn is None:
            print("Errore di connessione al database")
            return None

        result = []
        cursor = conn.cursor(dictionary=True)
        query = """ SELECT DISTINCT T1.album_id as album_id1, T2.album_id as album_id2
                    FROM track T1, track T2, playlist_track P1, playlist_track P2
                    WHERE T1.id = P1.track_id
                    AND T2.id = P2.track_id
                    AND P1.playlist_id = P2.playlist_id
                    AND T1.id < T2.id
                    AND T1.album_id < T2.album_id"""
        try:
            cursor.execute(query)

            for row in cursor:
                track = Connections(
                    album_id1=row["album_id1"],
                    album_id2=row["album_id2"],
                )
                result.append(track)

        except Exception as e:
            print(f"Errore query metodo_modello: {e}")
            result = None

        finally:
            cursor.close()
            conn.close()
        return result


