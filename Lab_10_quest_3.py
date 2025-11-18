import matplotlib.pyplot as plt
import numpy as np
import json
print("Малюю кругову діаграму")
def get_initial_book():
    return {
        "Prikhodko": "+380971112233", "Kropyvnytskyi": "+380662223344", "Romanenko": "+380933334455",
        "Derizemlya": "+380504445566", "Zhuk": "+380675556677", "Kuryanov": "+380996667788",
        "Dubovets": "+380637778899", "Stroganov": "+380958889900", "Nikolaenko": "+380689990011",
        "Dron": "+380960001122"
    }
phone_book = get_initial_book()
categories = {
    'Kyivstar (067, 068, 096, 097)': 0,
    'Vodafone (050, 066, 095, 099)': 0,
    'Lifecell (063, 093)': 0
}
for phone in phone_book.values():
    prefix = phone[3:6]
    if prefix in ['067', '068', '096', '097']:
        categories['Kyivstar (067, 068, 096, 097)'] += 1
    elif prefix in ['050', '066', '095', '099']:
        categories['Vodafone (050, 066, 095, 099)'] += 1
    elif prefix in ['063', '093']:
        categories['Lifecell (063, 093)'] += 1
data_values = list(categories.values())
labels_ingredients = list(categories.keys())
fig, ax = plt.subplots(figsize=(10, 6), subplot_kw=dict(aspect="equal"))
def func(pct, allvals):
    absolute = int(np.round(pct/100.*np.sum(allvals)))
    return f"{pct:.1f}%\n({absolute:d} контактів)"
wedges, texts, autotexts = ax.pie(data_values, 
                                  autopct=lambda pct: func(pct, data_values),
                                  textprops=dict(color="w"), 
                                  startangle=90)
ax.legend(wedges, labels_ingredients,
          title="Мобільні оператори", 
          loc="center left",
          bbox_to_anchor=(1, 0, 0.5, 1))
plt.setp(autotexts, size=8, weight="bold")
ax.set_title("Розподіл контактів за операторами")
plt.tight_layout() 
plt.savefig('diagrama.png')
print("Графік збережено у файл 'diagrama.png'")