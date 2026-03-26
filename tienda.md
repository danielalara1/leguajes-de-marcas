CREATE TABLE "usuarios" (
	"id"	INTEGER,
	"nombre"	TEXT,
	"email"	TEXT UNIQUE,
	"password"	TEXT,
	"direccion"	TEXT,
	PRIMARY KEY("id" AUTOINCREMENT)
);
CREATE TABLE "categoria" (
	"categoria_id"	INTEGER,
	"precio"	NUMERIC,
	"num_pedido"	INTEGER,
	PRIMARY KEY("categoria_id")
);

CREATE TABLE "productos" (
	"id"	INTEGER,
	"precio"	NUMERIC,
	"numero_producto"	TEXT,
	"descripcion_producto"	TEXT,
	"categoria_id"	INTEGER,
	"stock"	INTEGER DEFAULT 10,
	PRIMARY KEY("id" AUTOINCREMENT),
	FOREIGN KEY("categoria_id") REFERENCES "categoria"("categoria_id")
);