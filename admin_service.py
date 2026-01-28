import pyodbc
from datetime import datetime

class AdminService:
    def __init__(self):
        self.conn = pyodbc.connect(
            "Driver={SQL Server};"
            "Server=Niha-Shahzeb\\MYSQLSERVER1;"
            "Database=ArtGallery2;"
            "Trusted_Connection=yes;"
        )

    def create_exhibition(self, data):
        try:
            cursor = self.conn.cursor()
            cursor.execute("""
                INSERT INTO exhibition (admin_id, name, location, start_date, end_date, theme, ticketPrice)
                OUTPUT INSERTED.exhibition_id
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (data["admin_id"], data["name"], data["location"], data["start_date"], 
                  data["end_date"], data["theme"], data["ticketPrice"]))
            
            new_exhibition_id = cursor.fetchone()[0]
            self.conn.commit()
            return new_exhibition_id
        except Exception as e:
            print("DB Error:", e)
            return None

    def assign_artwork_to_exhibition(self, exhibition_id, artwork_id):
        try:
            cursor = self.conn.cursor()

            cursor.execute(
                "SELECT title, artist_id, category, price, created_at FROM artwork WHERE artwork_id = ?",
                artwork_id
            )
            artwork = cursor.fetchone()
            if not artwork:
                return False
            title, artist_id, category, price, created_at = artwork

            cursor.execute("SELECT firstname, lastname FROM artists WHERE artist_id = ?", artist_id)
            artist = cursor.fetchone()
            artistName = f"{artist[0]} {artist[1]}"

            cursor.execute("""
                INSERT INTO ExhibitionArtwork (exhibition_id, artworkName, artistName, category, artwork_id, status, price, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (exhibition_id, title, artistName, category, artwork_id, 'OnExhibition', price, created_at))

            self.conn.commit()
            return True
        except Exception as e:
            print("DB Error:", e)
            return False
        
    def get_all_exhibitions(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT exhibition_id, name, location, start_date, end_date, theme, ticketPrice
            FROM Exhibition
        """)
        rows = cursor.fetchall()

        exhibitions = []
        for r in rows:
            exhibitions.append({
                "exhibition_id": r[0],
                "name": r[1],
                "location": r[2],
                "startDate": r[3],
                "endDate": r[4],
                "theme": r[5],
                "ticketPrice": r[6]
            })
        return exhibitions


    def get_artworks_for_exhibition(self, exhibition_id):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT a.artwork_id, a.title
            FROM ExhibitionArtwork ea
            LEFT JOIN Artwork a ON ea.artwork_id = a.artwork_id
            WHERE ea.exhibition_id = ?
        """, exhibition_id)
        rows = cursor.fetchall()
        return [{"artworkID": r[0], "artworkName": r[1]} for r in rows]


    def exhibition_exists(self, exhibition_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT 1 FROM Exhibition WHERE exhibition_id = ?", exhibition_id)
        return cursor.fetchone() is not None

    def get_exhibition_by_id(self, ex_id):
        cursor = self.conn.cursor()
        """Return a single exhibition's details as a dictionary"""
        query = "SELECT exhibition_id, name, location, start_date, end_date, theme, ticketPrice FROM Exhibition WHERE exhibition_id = ?"
        cursor.execute(query, ex_id)
        row = cursor.fetchone()
        if row:
            return {
                'exhibition_id': row[0],
                'name': row[1],
                'location': row[2],
                'startDate': row[3],
                'endDate': row[4],
                'theme': row[5],
                'ticketPrice': float(row[6])
            }
        else:
            return None
        
    def get_all_artworks(self):
        """Return all artworks as a list of dictionaries"""
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT artwork_id, title FROM Artwork WHERE status='Available'")
            rows = cursor.fetchall()
            artworks = []
            for row in rows:
                artworks.append({
                    'artworkID': row.artwork_id,
                    'artworkName': row.title
                })
            return artworks
        except Exception as e:
            print("Error fetching artworks:", e)
            return []
        
    def update_exhibition(self, exhibition_id, name, location, start_date, end_date, theme, ticket_price):
        try:
            cursor = self.conn.cursor()
            cursor.execute(
                """
                UPDATE Exhibition
                SET name = ?,
                    location = ?,
                    start_date = ?,
                    end_date = ?,
                    theme = ?,
                    ticketPrice = ?
                WHERE exhibition_id = ?
                """,
                (name, location, start_date, end_date, theme, ticket_price, exhibition_id)
            )
            self.conn.commit()

        except Exception as e:
            print("Error updating exhibition:", e)
            raise


        
    def update_exhibition_artworks(self, exhibition_id, artwork_ids):
        """
        Update the artworks assigned to a specific exhibition.
        This will remove previous links and add the new ones.
        """
        try:
            cursor = self.conn.cursor()
            
            # Remove old links
            cursor.execute("DELETE FROM ExhibitionArtwork WHERE exhibition_id = ?", exhibition_id)
            
            # Add new links
            for art_id in artwork_ids:
                cursor.execute(
                    "INSERT INTO ExhibitionArtwork (exhibition_id, artwork_id) VALUES (?, ?)",
                    (exhibition_id, art_id)
                )

            self.conn.commit()

        except Exception as e:
            print("Error updating exhibition artworks:", e)
            raise e

