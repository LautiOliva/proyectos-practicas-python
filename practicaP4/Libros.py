class Libro:
    def __init__(self, isbn, titulo, autor, cod_idioma, precio_venta):
        self.isbn = isbn # 13 dig
        self.titulo = titulo
        self.autor = autor
        self.cod_idioma = cod_idioma # 1 al 5 dig
        self.precio_venta = precio_venta


    def __str__(self):
        idiomas = "Espanol", "Ingles", "Portugues", "Frances", "Italiano"
        return (f"ISBN: {str(self.isbn)} - Titulo: {self.titulo} - Autor: {self.autor} "
                f"- Codigo idioma: {str(idiomas[self.cod_idioma - 1])} - Precio de venta: {str(self.precio_venta)}")
