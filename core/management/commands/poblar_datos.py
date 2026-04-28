from core.models import *

#crear autores 
autor1= Autor.objects.create (nombre="inma Rubiales", nacionalidad="España" )
autor2= Autor.objects.create (nombre ="Isabel Allende", nacionalidad= "Chilena")
autor3= Autor.objects.create (nombre =" Napoleon Hill", nacionalidad= "EEUU")
autor4= Autor.objects.create (nombre ="J.R.R. Tolkien", nacionalidad= "Sudafrica")
autor5= Autor.objects.create (nombre ="María Paz Riofrío", nacionalidad= "Ecuador")

#crear libros
libro1 = Libro.objects.create (titulo="El arte de ser nosotros", fecha_publicacion= "2024-10-23", resumen="aceptacion", autor=autor1)
libro2 = Libro.objects.create (titulo="El viento conoce mi nombre", fecha_publicacion= "2023-05-06", resumen="Perdida familiar", autor=autor2)
libro3 = Libro.objects.create (titulo="Mas astuto que el Diablo", fecha_publicacion= "2023-05-06", resumen="Más Astuto Que El Diablo(1938) de Napoleon Hill es una obra de superación personal que utiliza una entrevista imaginaria entre el autor y el diablo para revelar cómo el miedo, la procrastinación y la falta de propósito controlan la mente humana. Hill enseña a superar estos obstáculos con siete principios para alcanzar el éxito", autor=autor3)
libro4 = Libro.objects.create (titulo="El Señor de los Anillos", fecha_publicacion= "2023-05-06", resumen="Su historia se desarrolla en la Tercera Edad del Sol de la Tierra Media, un lugar ficticio poblado por hombres y otras razas antropomorfas, como los hobbits, los elfos o los enanos, así como por muchas otras criaturas reales y fantásticas. La novela narra el viaje del protagonista principal, Frodo Bolsón, hobbit de la Comarca, para destruir el Anillo Único y la consiguiente guerra que provocará el enemigo para recuperarlo, ya que es la principal fuente de poder de su creador, el señor oscuro Sauron.", autor=autor4)
libro5 = Libro.objects.create (titulo="El gato que regaló sus vidas", fecha_publicacion="2022-06-15",resumen= "Seis gatos, cada uno de ellos con una personalidad diferente, viven con una niña triste y silenciosa; son su compañía, sus cómplices y familia. En una tarde lluviosa de domingo, un viejo y sabio gato decide contarle a ella y a los otros gatos la historia que ocasionó la gran pena de amor que lo acompaña. Así fue como apareció un dolido relato que desafiaba, con valentía y esperanza, a la propia muerte. ", autor=autor5)

#crear reseñas
resena1= Resena.objects.create (texto="el libro es bueno, Muy linda historia, de superación, de autoconocimiento, de amor y amistad sin condiciones", calificacion= "5", fecha= "2026-04-24", libro= libro1)
resena1= Resena.objects.create (texto="Vale la pena leerlo", calificacion= "4", fecha= "2026-02-14", libro= libro2)
