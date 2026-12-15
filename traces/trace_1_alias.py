# Trace : python tracer.py traces/trace_1_alias.py
# Devinez d'abord ce qui sera affiché, puis lancez la trace.
stock = ["Paracétamol", "Amoxicilline", "Ibuprofène"]
stock_avant = stock
stock.remove("Amoxicilline")
print(stock_avant)
