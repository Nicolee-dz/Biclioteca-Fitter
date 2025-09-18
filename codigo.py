from fitter import Fitter
import matplotlib.pyplot as plt

alturas = [
    160, 165, 170, 172, 168, 175, 180, 177, 169, 174,
    166, 171, 173, 167, 162, 178, 176, 181, 179, 172,
    170, 168, 165, 174, 176, 169, 173, 171, 175, 180,
    178, 177, 172, 174, 166, 167, 162, 165, 168, 170,
    182, 183, 181, 179, 177, 176, 174, 172, 171, 169,
    160, 161, 162, 164, 163, 165, 167, 166, 168, 170,
    175, 176, 177, 178, 179, 180, 181, 182, 183, 184,
    172, 173, 171, 169, 168, 170, 174, 176, 178, 180,
    165, 167, 169, 171, 173, 175, 177, 179, 181, 183,
    160, 162, 164, 166, 168, 170, 172, 174, 176, 178]

# Se ajusta con distribuciones comunes: 
f = Fitter(alturas,
           distributions=['norm', 'expon', 'gamma', 'lognorm'])
f.fit()

# Resumen en consola
print("📊 Resumen de ajustes:")
f.summary()


mejor = list(f.get_best().keys())[0] #devuelve un diccionario con la mejor distribución y los parámetros que la ajustan.
print(f"\n✅ Conclusión: La mejor distribución para estas alturas es **{mejor}**")

# Gráfico comparativo
plt.show()
