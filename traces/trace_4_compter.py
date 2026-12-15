# Trace : python tracer.py traces/trace_4_compter.py
# Devinez d'abord ce qui sera affiché, puis lancez la trace.
depenses = {}
for client, montant in [("C042", 500), ("C117", 1800), ("C042", 250)]:
    depenses[client] = depenses.get(client, 0) + montant
print(depenses)
print(depenses["C042"])
