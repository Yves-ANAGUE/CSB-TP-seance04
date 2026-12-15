# Trace : python tracer.py traces/trace_3_copie.py
# Devinez d'abord ce qui sera affiché, puis lancez la trace.
stock = ["Paracétamol", "Amoxicilline", "Ibuprofène"]
stock_avant = stock.copy()
stock.remove("Amoxicilline")
print(stock_avant)
print(stock)
