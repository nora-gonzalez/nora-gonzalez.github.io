#Comandos especiales: , para ver el código generado hasta ahora.  : para cambiar el tipo de variable predeterminado (ha de ir seguido de un parámetro que sería dicha variable)
codigo = ""
res = ""
default = "varChar (9)"
atributoActual = ""
tablaActual = ""
while res != ".":
    res = input("Inserta el nombre de la siguiente tabla o escribe '.' para terminar la base de datos.")
    if res != "." and res != "," and res[0] != ":":
        tablaActual = res
        codigo += "CREATE TABLE " + tablaActual + " (\n "
        pk = "constraint PK_" + tablaActual + " Primary Key ("
        pks = False
        fk = ""
        fks = 0
        while res != ".":
            res = input("Inserta el nombre del siguiente atributo o escribe '.' para terminar la tabla.")
            if res != "." and res != "," and res[0] != ":":
                atributoActual = res
                codigo += atributoActual + " " + default
                res = input("Especifica tu atributo: Si es not null, incluye una n, si es primary key, incluye una p, si es foreign key, incluye una f, si es unique, incluye una u (Ejemplo: npf sería un atributo que es not null, primary key y foreign key)")
                if "n" in res:
                    codigo += " not null"
                if "u" in res:
                    codigo += " unique"
                if "p" in res:
                    if pks:
                        pk += ", " + atributoActual
                    else:
                        pk += atributoActual
                        pks = True
                if "f" in res:
                    fks += 1
                    fk += " constraint FK_" + tablaActual + str(fks) + " Foreign Key (" + atributoActual + ") REFERENCES " + input("¿A qué tabla pertenece?") + " (" + atributoActual + ") ON DELETE CASCADE ON UPDATE CASCADE,\n"
                codigo += ",\n "
            elif res == ",":
                print("El código generado hasta ahora es:\n" + codigo + "\nPrimary keys acumuladas:\n" + pk + "\nForeign keys acumuladas:\n" + fk)
            elif res[0] == ":":
                default = res[1:]
                print("La variable predeterminada ha cambiado a: " + default)
        codigo += pk + "),\n" + fk + "\n)\n"
        res = ""
    elif res == ",":
        print("El código generado hasta ahora es:\n" + codigo + "\nPrimary keys acumuladas:\n" + pk + "\nForeign keys acumuladas:\n" + fk)
    elif res[0] == ":":
        default = res[1:]
        print("La variable predeterminada ha cambiado a: " + default)
print("\nHe aquí el resultado del código:\n"+codigo)