import cartopy.crs as ccrs
import matplotlib.pyplot as plt

# Mollweide projeksiyonu ile yeni bir eksen oluşturma
ax = plt.axes(projection=ccrs.Mollweide())

# Grafiğe standart bir dünya haritası görseli ekleme
ax.stock_img()

# Harita grafiğini gösterme
plt.show()