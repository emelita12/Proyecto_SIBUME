
# * Catálogo de medicamentos en memoria.
# * Cada dict tiene: nombre, concentracion, cantidad y ubicacion (sede donde se encuentra).
# * Los medicamentos con cantidad=0 se muestran como "Agotado" en la interfaz.
# * La lista tiene un campo 'id' que es el índice del ítem — lo usa el carrito para
# * identificar qué medicamento se está agregando sin necesitar la base de datos.

_lista = [
    {"nombre": "Acetaminofén",          "concentracion": "500 mg",             "cantidad": 150, "ubicacion": "Sede Cabecera"},
    {"nombre": "Acetaminofén",          "concentracion": "150 mg/5 ml Jarabe", "cantidad": 45,  "ubicacion": "Florida"},
    {"nombre": "Ácido Acetilsalicílico","concentracion": "100 mg",             "cantidad": 200, "ubicacion": "Centro"},
    {"nombre": "Albendazol",            "concentracion": "400 mg",             "cantidad": 30,  "ubicacion": "Piedecuesta"},
    {"nombre": "Alopurinol",            "concentracion": "100 mg",             "cantidad": 0,   "ubicacion": "Sede Cabecera"},
    {"nombre": "Amoxicilina",           "concentracion": "500 mg",             "cantidad": 80,  "ubicacion": "Florida"},
    {"nombre": "Amlodipino",            "concentracion": "5 mg",               "cantidad": 120, "ubicacion": "Centro"},
    {"nombre": "Atorvastatina",         "concentracion": "20 mg",              "cantidad": 95,  "ubicacion": "Piedecuesta"},
    {"nombre": "Atorvastatina",         "concentracion": "40 mg",              "cantidad": 0,   "ubicacion": "Sede Cabecera"},
    {"nombre": "Azitromicina",          "concentracion": "500 mg",             "cantidad": 25,  "ubicacion": "Florida"},
    {"nombre": "Beclometasona",         "concentracion": "250 mcg Inhalador",  "cantidad": 15,  "ubicacion": "Centro"},
    {"nombre": "Captopril",             "concentracion": "25 mg",              "cantidad": 60,  "ubicacion": "Piedecuesta"},
    {"nombre": "Carbamacepina",         "concentracion": "200 mg",             "cantidad": 40,  "ubicacion": "Sede Cabecera"},
    {"nombre": "Cefalexina",            "concentracion": "500 mg",             "cantidad": 55,  "ubicacion": "Florida"},
    {"nombre": "Ciprofloxacino",        "concentracion": "500 mg",             "cantidad": 30,  "ubicacion": "Centro"},
    {"nombre": "Clonazepam",            "concentracion": "2 mg",               "cantidad": 10,  "ubicacion": "Piedecuesta"},
    {"nombre": "Clotrimazol",           "concentracion": "1% Crema",           "cantidad": 20,  "ubicacion": "Sede Cabecera"},
    {"nombre": "Diclofenaco",           "concentracion": "50 mg",              "cantidad": 110, "ubicacion": "Florida"},
    {"nombre": "Diosmina",              "concentracion": "500 mg",             "cantidad": 0,   "ubicacion": "Centro"},
    {"nombre": "Doxiciclina",           "concentracion": "100 mg",             "cantidad": 35,  "ubicacion": "Piedecuesta"},
    {"nombre": "Enalapril",             "concentracion": "20 mg",              "cantidad": 140, "ubicacion": "Sede Cabecera"},
    {"nombre": "Espironolactona",       "concentracion": "25 mg",              "cantidad": 50,  "ubicacion": "Florida"},
    {"nombre": "Fluconazol",            "concentracion": "150 mg",             "cantidad": 18,  "ubicacion": "Centro"},
    {"nombre": "Fluoxetina",            "concentracion": "20 mg",              "cantidad": 45,  "ubicacion": "Piedecuesta"},
    {"nombre": "Furosemida",            "concentracion": "40 mg",              "cantidad": 75,  "ubicacion": "Sede Cabecera"},
    {"nombre": "Glibenclamida",         "concentracion": "5 mg",               "cantidad": 90,  "ubicacion": "Florida"},
    {"nombre": "Hidroclorotiazida",     "concentracion": "25 mg",              "cantidad": 130, "ubicacion": "Centro"},
    {"nombre": "Ibuprofeno",            "concentracion": "400 mg",             "cantidad": 200, "ubicacion": "Piedecuesta"},
    {"nombre": "Ibuprofeno",            "concentracion": "600 mg",             "cantidad": 0,   "ubicacion": "Sede Cabecera"},
    {"nombre": "Insulina Glargina",     "concentracion": "100 UI/ml",          "cantidad": 12,  "ubicacion": "Florida"},
    {"nombre": "Loratadina",            "concentracion": "10 mg",              "cantidad": 300, "ubicacion": "Centro"},
    {"nombre": "Losartán Potásico",     "concentracion": "50 mg",              "cantidad": 500, "ubicacion": "Piedecuesta"},
    {"nombre": "Losartán Potásico",     "concentracion": "100 mg",             "cantidad": 0,   "ubicacion": "Sede Cabecera"},
    {"nombre": "Metformina",            "concentracion": "850 mg",             "cantidad": 400, "ubicacion": "Florida"},
    {"nombre": "Metimazol",             "concentracion": "5 mg",               "cantidad": 20,  "ubicacion": "Centro"},
    {"nombre": "Metoclopramida",        "concentracion": "10 mg",              "cantidad": 65,  "ubicacion": "Piedecuesta"},
    {"nombre": "Metoprolol Succinato",  "concentracion": "50 mg",              "cantidad": 85,  "ubicacion": "Sede Cabecera"},
    {"nombre": "Naproxeno",             "concentracion": "500 mg",             "cantidad": 120, "ubicacion": "Florida"},
    {"nombre": "Nifedipino",            "concentracion": "30 mg",              "cantidad": 40,  "ubicacion": "Centro"},
    {"nombre": "Nitrofurantoína",       "concentracion": "100 mg",             "cantidad": 25,  "ubicacion": "Piedecuesta"},
    {"nombre": "Omeprazol",             "concentracion": "20 mg",              "cantidad": 600, "ubicacion": "Sede Cabecera"},
    {"nombre": "Prednisolona",          "concentracion": "5 mg",               "cantidad": 55,  "ubicacion": "Florida"},
    {"nombre": "Propranolol",           "concentracion": "40 mg",              "cantidad": 70,  "ubicacion": "Centro"},
    {"nombre": "Ranitidina",            "concentracion": "150 mg",             "cantidad": 0,   "ubicacion": "Piedecuesta"},
    {"nombre": "Salbutamol",            "concentracion": "100 mcg Inhalador",  "cantidad": 30,  "ubicacion": "Sede Cabecera"},
    {"nombre": "Sertralina",            "concentracion": "50 mg",              "cantidad": 20,  "ubicacion": "Florida"},
    {"nombre": "Sulfato Ferroso",       "concentracion": "200 mg",             "cantidad": 180, "ubicacion": "Centro"},
    {"nombre": "Tamsulosina",           "concentracion": "0.4 mg",             "cantidad": 50,  "ubicacion": "Piedecuesta"},
    {"nombre": "Tramadol",              "concentracion": "50 mg",              "cantidad": 0,   "ubicacion": "Sede Cabecera"},
    {"nombre": "Vitamina C",            "concentracion": "500 mg",             "cantidad": 250, "ubicacion": "Florida"},
]

# * se agrega el campo 'id' (índice) a cada ítem para poder identificarlo
# * desde la URL del carrito sin necesitar la base de datos.
medicamentos = [dict(m, id=i) for i, m in enumerate(_lista)]
