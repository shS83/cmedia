# Cmedia

Cmedia on päätteen mediaselain kuville, videoille ja äänelle. Asenna ensin
Chafa, FFmpeg ja uv. Ohjelma tarvitsee Pythonin 3.13 tai uudemman.

## Asennus ja päivitys

Aja projektin juurihakemistossa

```bash
./install.sh
~/.local/bin/cmedia --version
~/.local/bin/cmedia ~/Pictures
```

Asennin käyttää oman hakemistonsa lähdekoodia. Voit myös valita toisen
lähdehakemiston komennolla `./install.sh ~/Code/cmedia`. Asennin asentaa
Cmedian uudelleen uv:n eristettyyn ympäristöön ja tarkistaa käynnistimen.

Versiossa 0.1.1 V2-piirto on valmiina. Vanhaa `patch_cmedia.py`-skriptiä
ei tarvitse ajaa. Esikatselu ja katselin tarkistavat Chafan tuen
`--probe=off`- ja `--scale=max`-valinnoille.

Linux Essentialsissa käytä `--reinstall` jo asennetun työkalun päivittämiseen.
Valitse paikallinen klooni parametrilla `--source cmedia="$HOME/Code/cmedia"`
tai hae GitHubin root-haara parametrilla `--latest`.
