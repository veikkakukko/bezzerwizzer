# Bezzerwizzer-lisäkysymykset

**Pelaa selaimessa: https://veikkakukko.github.io/bezzerwizzer/**

Suomenkielinen tietovisa, jossa on 2 000 kysymystä: 20 kategoriaa ja 100 kysymystä kussakin. Sovellus toimii puhelimella ja tietokoneella. Sitä ei tarvitse asentaa, eikä siihen tarvitse kirjautua.

Kysymykset sopivat lisäkysymyksiksi Bezzerwizzer-lautapeliin tai sellaisenaan tietovisaan.

## Näin pelaat

1. Avaa [sovellus](https://veikkakukko.github.io/bezzerwizzer/) ja valitse kategoria sen symbolista.
2. Lue kysymys ääneen. Joissakin kysymyksissä on valmiit vastausvaihtoehdot.
3. Paina **Näytä vastaus**, kun kaikki ovat vastanneet.
4. Paina **Sulje kysymys**, niin pääset takaisin kategorioihin.

Kysymykset tulevat satunnaisessa järjestyksessä. Sama kysymys toistuu vasta, kun kategorian kaikki kysymykset on käyty läpi. Päänäkymän **Sekoita kysymykset** -napilla voit sekoittaa järjestyksen uudelleen, esimerkiksi ennen uutta peliä. Järjestys tallentuu vain omaan selaimeesi.

## Kategoriat

Arkkitehtuuri, Design, Elokuva, Historia, Ihminen, Kieli, Kirjallisuus, Liike-elämä, Luonto, Maantieto, Musiikki, Perinteet & Uskomukset, Politiikka, Ruoka & Juoma, Taide, Tekniikka & Pelit, Televisio, Tiede, Urheilu ja Yhteiskunta.

## Löysitkö virheen?

Vastaukset on tarkistettu joulukuussa 2026, pääosin Wikipediasta. Osa tiedoista, kuten ennätykset ja henkilöiden tehtävät, voi vanhentua. Voit ilmoittaa virheestä [GitHubissa](https://github.com/veikkakukko/bezzerwizzer/issues).

## Kysymysten muokkaaminen

Kysymykset ovat kansiossa `kysymykset/`, yksi rivi kysymystä kohti:

```
kysymys|vastaus
kysymys|vastaus|vaihtoehto a;vaihtoehto b;vaihtoehto c;vaihtoehto d
```

Tarkista ja rakenna muutokset (vaatii Python 3:n):

```bash
python3 tarkista.py && python3 rakenna.py
```

## Huomautus

Tämä on epävirallinen harrastusprojekti, jolla ei ole yhteyttä Bezzerwizzer-pelin julkaisijaan.
