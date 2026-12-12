# Kütüphaneleri içe aktarma
import cartopy.crs as ccrs  # Coğrafi veriler ve projeksiyonlarla çalışmak için modülü içe aktarma
import matplotlib.pyplot as plt  # Grafikler oluşturmak ve göstermek için modülü içe aktarma

# PlateCarree projeksiyonu ile yeni bir eksen oluşturma
ax = plt.axes(projection=ccrs.PlateCarree())

# Grafiğe kıyı şeritlerini ekleme
ax.coastlines()

# Harita grafiğini gösterme
plt.show()