# class ArtistService:
#     def __init__(self, conn, artist_id):
#         self.conn = conn
#         self.cursor = self.conn.cursor()
#         self.artist_id=artist_id

#     def upload_artwork(self, artist_id, title, description, image_path):
#         try:
#             query = """
#                 INSERT INTO Artworks (artist_id, title, description, image_path)
#                 VALUES (?, ?, ?, ?)
#             """
#             self.cursor.execute(query, (artist_id, title, description, image_path))
#             self.conn.commit()
#             return True
#         except Exception as e:
#             print("Error uploading artwork:", e)
#             return False

#     # def get_artworks(self, artist_id):
#     #     self.cursor.execute("SELECT * FROM Artworks WHERE artist_id = ?", (artist_id,))
#     #     return self.cursor.fetchall()

#     def get_artworks_by_artist(self, artist_id):
#         self.cursor.execute("""
#             SELECT artwork_id, title, category, description,status, price, imageLink
#             FROM Artwork
#             WHERE artist_id=?
#         """, (artist_id,))
#         rows = self.cursor.fetchall()
#         return [{
#             'artworkID': r[0],
#             'title': r[1],
#             'category': r[2],
#             'description': r[3],
#             'status':r[4],
#             'price': r[5],
#             'imageLink': r[6]
#         } for r in rows]

#     def get_artwork_by_id(self, artwork_id):
#         cursor = self.conn.cursor()
#         cursor.execute("""
#             SELECT artwork_id, title, description, category, price, imageLink, status
#             FROM Artwork
#             WHERE artwork_id = ? AND artist_id = ?
#         """, (artwork_id, self.artist_id))
#         row = cursor.fetchone()
#         if row:
#             return {
#                 "artwork_id": row[0],
#                 "title": row[1],
#                 "description": row[2],
#                 "category": row[3],
#                 "price": row[4],
#                 "imageLink": row[5],
#                 "status": row[6]
#             }
#         return None


#     def update_artwork(self, artwork_id, title, description, category, price, imageLink):
#         self.cursor.execute("""
#             UPDATE Artwork
#             SET title=?, description=?, category=?, price=?, imageLink=?
#             WHERE artwork_id=? AND artist_id=?
#         """, (title, description, category, price, imageLink, artwork_id, self.artist_id))
#         self.conn.commit()

#     def delete_artwork(self, artwork_id):
#         self.cursor.execute("""
#             DELETE FROM Artwork
#             WHERE artwork_id=? AND artist_id=?
#         """, (artwork_id, self.artist_id))
#         self.conn.commit()

#     def get_exhibitions(self):
#         self.cursor.execute("SELECT * FROM Exhibitions")
#         return self.cursor.fetchall()


class ArtistService:
    def __init__(self, conn, artist_id):
        self.conn = conn
        self.cursor = self.conn.cursor()
        self.artist_id = artist_id

    def get_artworks_by_artist(self):
        self.cursor.execute("""
            SELECT artwork_id, title, description,  category,price, status, imageLink
            FROM Artwork
            WHERE artist_id = ?
        """, (self.artist_id,))
        rows = self.cursor.fetchall()
        return [
            {
                "artwork_id": r[0],
                "title": r[1],
                "description": r[2],
                "category": r[3],
                "price": r[4],
                "imageLink": r[5] ,
                "status": r[6] if r[6] else "Available"
            }
            for r in rows
        ]

    def get_artwork_by_id(self, artwork_id):
        self.cursor.execute("""
            SELECT artwork_id, title, category, description, price, status, imageLink
            FROM Artwork
            WHERE artwork_id = ? AND artist_id = ?
        """, (artwork_id, self.artist_id))
        r = self.cursor.fetchone()
        if r:
            return {
                "artwork_id": r[0],
                "title": r[1],
                "category": r[2],
                "description": r[3],
                "price": r[4],
                "status": r[5] if r[5] else "Available",
                "imageLink": r[6]
            }
        return None

    def update_artwork(self, artwork_id, title, description, category, price, imageLink):
        self.cursor.execute("""
            UPDATE Artwork
            SET title=?, description=?, category=?, price=?, imageLink=?
            WHERE artwork_id=? AND artist_id=?
        """, (title, description, category, price, imageLink, artwork_id, self.artist_id))
        self.conn.commit()

    def delete_artwork(self, artwork_id):
        self.cursor.execute("""
            DELETE FROM Artwork
            WHERE artwork_id=? AND artist_id=?
        """, (artwork_id, self.artist_id))
        self.conn.commit()

    def get_all_exhibitions(self):
        """Return a list of all exhibitions from the DB"""
        try:
            query = """
                SELECT exhibition_id, name, location, start_date, end_date, theme, ticketPrice
                FROM Exhibition
            """
            self.cursor.execute(query)
            rows = self.cursor.fetchall()
            exhibitions = []
            for r in rows:
                exhibitions.append({
                    "exhibition_id": r[0],
                    "name": r[1],
                    "location": r[2],
                    "start_date": r[3],
                    "end_date": r[4],
                    "theme": r[5],
                    "ticketPrice": r[6]
                })
            return exhibitions
        except Exception as e:
            print("Error fetching exhibitions:", e)
            return []
        
    def get_artworks_by_exhibition(self, exhibition_id):
        self.cursor.execute("""
            SELECT a.artwork_id, a.title, a.category, a.description, a.status, a.price, a.imageLink
            FROM ExhibitionArtwork ea
            JOIN Artwork a ON ea.artwork_id = a.artwork_id
            WHERE ea.exhibition_id = ?
        """, (exhibition_id,))
        rows = self.cursor.fetchall()
        return [{
            "artwork_id": r[0],
            "title": r[1],
            "category": r[2],
            "description": r[3],
            "status": r[4],
            "price": r[5],
            "imageLink": r[6]
        } for r in rows]