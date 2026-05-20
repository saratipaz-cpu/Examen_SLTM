# Examen_SLTM
# Importar biblioteca que permite conexion con MySQL
import mysql.connector

# Conexion con DB
conexion = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "123456789",
    database = "restaurante_db"
)

cursor = conexion.cursor()

# Iniciar ciclo repetitivo
while True:
    print("/*/*/* SISTEMA MENU DE RESTAURANTE /*/*/*")
    print("1. Agregar plato")
    print("2. Eliminar plato")
    print("3. Mostrar el menu actual")
    print("4. Salir del sistema")

    op = input("/- Ingrese el numero de su opcion: ")

    # Opcion 1 Elegida por el usuario: Agregar plato
    if op == "1":
        # Aviso de que ha elegido la primera opcion
        print()
        print("/--- AGREGAR PLATO ---/")
        print()
        plato = input("/- Ingrese el nombre del plato que desea agregar: ").strip()

        if plato:
            # Ingresar la instruccion SQL que se va a realizar
            sql = "INSERT INTO platos (nombre) VALUES (%s)"

            valores = (plato,)

            # Guarda la instruccion SQL escrita anteriormente
            cursor.excute(sql,valores)

            # Manda la instruccion SQL a DB 
            conexion.commit()

            # Mostrar mensaje que se ha agregado
            print(f"El plato '{plato}' se ha agregado correctamente! :D")

        # Si el plato no se pudo agregar correctamente
        else: 
            print(f"El plato '{plato}' no se ha podido ingresar")

    # El usuario ha elegido la opcion 2: Eliminar plato
    elif op == "2":
        print()
        print("/--- ELIMINAR PLATO ---/")
        print()

        # Se le pide al usuario ingresar el nombre del plato a eliminar
        plato = input("/- Ingrese el nombre del plato que desea eliminar: ").strip()

        # Instruccion SQL que indica que elemento eliminar de la DB
        sql = "DELETE FROM platos WHERE nombre = %s"

        valores = (plato,)

        # Se guardan la instruccion SQL que se ha mencionado anteriormente
        cursor.excute(sql, valores)

        # Manda la instruccion a la DB en MySQL para ser realizada
        plato = conexion.commit()


        # Si se ha realizado alguna modificacion en la fila 
        if cursor.rowcount() > 0:
            print("El plato ha sido eliminado exitosamente!")

        else: 
            # Si no se enconto lo buscado
            print("El plato no se ha encontrado D:")

    # Opcion 3 elegida por el usuario : Mostrar menu actual 
    elif op == "3":
        print()
        # Instruccion SQL que permite observar los elementos ingresados a DB
        cursor.execute("SELECT id, nombre FROM platos")

        # Indica los resultados obtenidos
        platos = conexion.fetchall()

        # Si en la DB en la tabla platos no se encuentra ningun elemento ingresado
        if len(platos) == 0:
            print("No se ha nada dentro del menu del restaurante!")
        else: 
            # Si se encuentran elementos 
            print("/--- MENU ACTUAL ---/")

            # {plato[0]} --> ID
            # {plato[1]} --> nombre
            for plato in platos:
                print(f"{plato[0]}. {plato[1]}")
            print()

    # Opcion 4 Elegida por el usuario: Salir
    elif op == "4":
        print()
        print("GRACIAS POR UTILIZAR NUESTRO PROGRAMA!")
        print("¡Hasta pronto!")
        print("Cerrando sistema...")
        break

    # Si ingresa un numero que no esta en el rango del menu
    else:
        print("¡ERROR! Debe elegir un numero del 1 al 4 D:")
# Se cierra el paso a la BD
cursor.close()

# Se cierra completamente la conexion a DB
conexion.close()