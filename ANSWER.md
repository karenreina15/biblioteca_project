**ANSWER**

1\. La Base de Datos y el ORM

Para no trabajar directamente con un software de base de datos (por ejemplo, SQL), se trabajó con el ORM de Django definiendo los modelos en models.py. La estructura se basa en tres tablas principales con relaciones de "Uno a Muchos":

•	Autor: Es la tabla principal e independiente.

•	Libro: Se conectó a la tabla Autor usando un ForeignKey (models.CASCADE). Se agregó el atributo 'libros' para poder consultar la lista de libros directamente desde un autor específico más adelante.

•	Resena: Se conectó a Libro con otro ForeignKey (resenas'), ya que un libro puede tener muchas reseñas, pero cada reseña pertenece a un solo libro.

2\. Validaciones fuertes (El método clean)

Aunque Django cuenta con validaciones automáticas en el panel de administrador (como no permitir campos vacíos gracias a blank=False), si se crean datos directamente a través de un script, se pueden estar enviando datos incorrectos, por eso se creó el método clean().

Además, en los modelos Autor y Libro, se validó que no se puedan guardar nombres o títulos compuestos de solo espacios. Se utilizó el método.strip() de Python para limpiar el texto; si después de limpiarlo el valor queda vacío (""), el código lanza un ValidationError.

También se validó algo más en resena, ya que es necesario asegurar que la calificación esté entre 1 y 5. En llegado caso que se mandé algo vacío, Python lo interpreta como None. Al intentar comparar None con un número (ej. None > 5), la aplicación arroja un TypeError.

3\. Configuración del Admin (admin.py)

Para lograr que el panel de administración sea fácil de usar y evite que el admin tenga que saltar de ventana en ventana, se implementó lo siguiente:

•	Se utilizaron los decoradores @admin.register() para mantener un código más organizado.

•	Se agregó list\_display para visualizar los registros en forma de tabla y search\_fields (con el símbolo ^ para que las búsquedas coincidan exactamente desde el inicio de la palabra).

•	Inlines: Para mejorar la interfaz visual, se utilizó admin.TabularInline para conectar a los autores con sus libros, y a los libros con sus reseñas. Así, al entrar a editar a un autor, aparece una tabla en la parte inferior para agregarle libros desde esa misma pantalla. Se colocó con extra = 0 para evitar que aparecieran filas vacías innecesarias y mantener la vista limpia.

4\. Poblando los datos (poblar\_datos.py)

Finalmente, para evitar el registro manual de autores y libros desde el panel de admin, se creó un script independiente llamado poblar\_datos.py.

Allí se importaron los modelos y se utilizó el método .objects.create() del ORM. Los registros se generaron en cascada: primero se instanciaron los autores, y luego esas variables creadas se asignaron al campo autor al momento de generar los libros, replicando la misma lógica con las reseñas.

