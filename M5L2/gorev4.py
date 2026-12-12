# Gerekli modülleri içeri aktarma
import matplotlib.pyplot as plt  # Matplotlib kütüphanesinden grafik oluşturma ve gösterme modülünü içe aktarma
import cartopy.crs as ccrs  # Cartopy kütüphanesinden coğrafi projeksiyonlarla çalışma modülünü içe aktarma
import cartopy.feature as cfeature  # Cartopy kütüphanesinden coğrafi özelliklerle çalışma modülünü içe aktarma

# Belirli bir bölge için kontur haritası oluşturan fonksiyon tanımlama
def create_contour_map(region):
    # Belirtilen boyutta ve PlateCarree projeksiyonu ile yeni bir Figure(figür) ve Axes(eksen) nesnesi oluşturma
    fig, ax = plt.subplots(figsize=(5, 5), subplot_kw={'projection': ccrs.PlateCarree()})
    
    # Verilen koordinatları kullanarak grafiğin sınırlarını (alanın kapsamını) ayarlama
    ax.set_extent(region['extent'], ccrs.PlateCarree())
    
    # Grafiğe coğrafi özellikler (kıyı şeritleri) ekleme
    ax.add_feature(cfeature.COASTLINE)
    
    # Grafiğe coğrafi özellikler (ülke sınırları) ekleme ve belirli bir çizgi stili belirleme
    ax.add_feature(cfeature.BORDERS, linestyle=':')

    # Grafiğe standart bir dünya haritası görüntüsü ekleme
    ax.stock_img()
    
    # Grafiği, bölgenin adına dayalı bir dosya adıyla kaydetme
    plt.savefig(f"{region['name'].replace(' ', '_')}.png")
    
    # Belleği boşaltmak için mevcut görüntüyü kapatma
    plt.close()

# Harita oluşturmak için bölgeleri listeleme
regions = [
    {'name': 'Africa', 'extent': [-20, 60, -40, 40]},  # Afrika
    {'name': 'Canada', 'extent': [-140, -50, 40, 85]},  # Kanada
    {'name': 'Japan', 'extent': [129, 146, 30, 46]},  # Japonya
    {'name': 'China', 'extent': [73, 135, 18, 54]},  # Çin
    {'name': 'India', 'extent': [68, 90, 6, 37]}  # Hindistan
]

# Listede bulunan her bölge için bir harita oluşturma
for region in regions:
    create_contour_map(region)