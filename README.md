# מפת הנצחה לחנן דרורי ז"ל

מפה אינטראקטיבית של המקומות בחייו של חנן, עם סיפורים, זיכרונות ותמונות.

**לצפייה:** פותחים את `index.html` בדפדפן (Chrome / Edge / Safari). הקובץ עצמאי, ונדרש חיבור לאינטרנט בשביל אריחי המפה (Esri) והתמונות (מהאתר rememberhanandrori.com).

## מבנה
- `index.html` – המפה המוכנה (קובץ אחד).
- `src/data2.py` – רשימת המקומות, הסיפורים והציטוטים. כותב את `src/data.json`.
- `src/lf_tpl.html` – תבנית העמוד (Leaflet).
- `src/lf_build.py` – בונה את `index.html` מהתבנית ומהנתונים.
- `src/memories.json`, `src/site_images.txt` – זיכרונות ושמות תמונות מהאתר.
- `src/vendor/` – Leaflet 1.9.4 ו-Leaflet.markercluster 1.5.3.

## עדכון
```
cd src
python3 data2.py     # אופציונלי: book.txt (טקסט הספר, לא בריפו) לבדיקת ציטוטים
python3 lf_build.py
```
