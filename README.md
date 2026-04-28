# **Proyecto Biblioteca en Django**

Este es un sistema de gestión de bibliotecas desarrollado con Django. Permite administrar de manera relacional Autores, Libros y Reseñas, asegurando la integridad de los datos mediante validaciones



#### **Requisitos previos**

Python 3.8+

pip

Virtualenv (recomendado)

Git



1. ##### **Instrucciones de Ejecución Local** 

**Clona o haz fork de este repositorio en tu cuenta de GitHub:**

git clone https://github.com/karenreina15/biblioteca_project
git clone 

cd biblioteca\_project



##### **2. Crea un entorno virtual** 

* python -m venv venv
* .\\venv\\Scripts\\actívate



##### **3. Instalar Django**

Con el entorno virtual activado, instala el framework:

* pip install django



##### **4. Aplicar las migraciones**

para crear las tablas (Autor, Libro, Resena) en la base de datos 

* python manage.py makemigrations
* python manage.py migrate



##### **5.Cargar datos iniciales (script de poblacion):**

* python manage.py shell
* exec(open('poblar\_datos.py', encoding='utf-8').read())
* exit()



##### **6. Crear un superusuario (Administrador)**

**Para poder acceder al panel de control y ver los datos poblados, crea una cuenta de administrador:**

**(El sistema pedirá un nombre de usuario, correo electrónico y contraseña).**



* python manage.py createsuperuser



##### **7.Ejecutar el servidor:**

python manage.py runserver

Accede a http://127.0.0.1:8000/admin/ e inicia sesión con las credenciales creadas



