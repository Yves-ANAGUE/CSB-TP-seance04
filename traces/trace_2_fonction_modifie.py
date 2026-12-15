# Trace : python tracer.py traces/trace_2_fonction_modifie.py
# Devinez d'abord ce qui sera affiché, puis lancez la trace.
def vendre(rayon, produit):
    rayon.remove(produit)

stock = ["Paracétamol", "Amoxicilline", "Ibuprofène"]
vendre(stock, "Ibuprofène")
print(stock)
