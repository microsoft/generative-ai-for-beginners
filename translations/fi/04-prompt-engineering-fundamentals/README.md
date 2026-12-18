# Prompt engineeringin perusteet

[![Prompt engineeringin perusteet](../../../translated_images/fi/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Johdanto
Tässä moduulissa käsitellään generatiivisen tekoälyn mallien tehokkaiden kehotteiden luomisen keskeisiä käsitteitä ja tekniikoita. Myös sillä on merkitystä, miten kirjoitat kehotteesi LLM:lle. Huolellisesti laaditulla kehotteella voi saada laadukkaamman vastauksen. Mutta mitä oikeastaan tarkoittavat esimerkiksi termit _kehote_ ja _prompt engineering_ ? Ja miten parannan kehotteen _syötettä_ , jonka lähetän LLM:lle? Näihin kysymyksiin yritämme vastata tässä ja seuraavassa luvussa.

_Generatiivinen tekoäly_ pystyy luomaan uutta sisältöä (esimerkiksi tekstiä, kuvia, ääntä, koodia jne.) käyttäjien pyyntöihin. Se onnistuu tämän avulla: _suuret kielimallit_ kuten OpenAI:n GPT ((”Generative Pre-trained Transformer”)) -sarja, jotka on koulutettu käyttämään luonnollista kieltä ja koodia.

Käyttäjät voivat nyt olla vuorovaikutuksessa näiden mallien kanssa tuttujen käyttötapojen, kuten keskustelun, avulla ilman teknistä osaamista tai koulutusta. Mallit perustuvat _kehotteisiin_ – käyttäjät lähettävät tekstimuotoisen syötteen, eli (kehotteen,) ja saavat tekoälyn vastauksen eli (täydennyksen.)Sen jälkeen he voivat keskustella tekoälyn kanssa monivaiheisesti ja muokata kehotettaan, kunnes vastaus vastaa heidän odotuksiaan.

Kehotteista on nyt tullut generatiivisten tekoälysovellusten ensisijainen _ohjelmointirajapinta,_ jonka avulla malleille kerrotaan, mitä niiden tulee tehdä, ja vaikutetaan saatujen vastausten laatuun. Prompt engineering on nopeasti kasvava tutkimusala, joka keskittyy kehotteiden _suunnitteluun ja optimointiin_ jotta vastaukset olisivat yhdenmukaisia ja laadukkaita suuressa mittakaavassa.

## Oppimistavoitteet

Tässä oppitunnissa opimme, mitä prompt engineering tarkoittaa, miksi se on tärkeää ja miten voimme laatia tehokkaampia kehotteita tiettyä mallia ja sovelluksen tavoitetta varten. Perehdymme prompt engineeringin keskeisiin käsitteisiin ja parhaisiin käytäntöihin sekä tutustumme vuorovaikutteiseen Jupyter Notebooks -hiekkalaatikkoympäristöön, jossa näemme käsitteiden soveltamista käytännön esimerkkeihin.

Oppitunnin päätteeksi osaamme:

1. selittää, mitä prompt engineering on ja miksi se on tärkeää.
2. kuvailla kehotteen osia ja niiden käyttötapoja.
3. oppia prompt engineeringin parhaat käytännöt ja tekniikat.
4. soveltaa opittuja tekniikoita käytännön esimerkkeihin OpenAI-päätepisteen avulla.

## Keskeiset termit

Prompt engineering: syötteiden suunnittelua ja hienosäätöä, jotta tekoälymalleja ohjataan tuottamaan haluttuja tuloksia.
Tokenisointi: tekstin muuntaminen pienemmiksi yksiköiksi eli tokeneiksi, joita malli pystyy ymmärtämään ja käsittelemään.
Ohjeistuksella hienosäädetyt LLM:t: suuret kielimallit ((LLM:t),) joita on hienosäädetty erityisillä ohjeilla vastausten tarkkuuden ja osuvuuden parantamiseksi.

## Oppimishiekkalaatikko

Prompt engineering on tällä hetkellä enemmän taidetta kuin tiedettä. Paras tapa kehittää tuntumaa siihen on _harjoitella enemmän_ ja kokeilla erilaisia vaihtoehtoja yhdistämällä sovellusalueen asiantuntemus suositeltuihin tekniikoihin ja mallikohtaisiin optimointeihin.

Tähän oppituntiin liittyvä Jupyter Notebook tarjoaa _hiekkalaatikko-_ ympäristön, jossa voit kokeilla oppimaasi sitä mukaa kuin etenet tai oppitunnin lopun koodaushaasteen yhteydessä. Harjoitusten suorittamiseen tarvitset seuraavat:

1. **Azure OpenAI -ohjelmointirajapinnan avaimen** – käyttöönotetun LLM:n palvelupäätepisteen.
2. **Python-ajoympäristön** – jossa Notebook voidaan suorittaa.
3. **Paikalliset ympäristömuuttujat** - _suorita nyt [SETUP-](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) vaiheet valmistautuaksesi_.

Notebook sisältää _aloitus-_ harjoituksia, mutta kannustamme sinua lisäämään omia _Markdown-_ (kuvauksia) ja _koodi-_ (kehotepyyntöjä) sisältäviä osioita, jotta voit kokeilla lisää esimerkkejä ja ideoita sekä kehittää tuntumaasi kehotteiden suunnitteluun.

## Kuvitettu opas

Haluatko saada kokonaiskuvan tämän oppitunnin sisällöstä ennen kuin aloitat? Tutustu tähän kuvitettuun oppaaseen, joka esittelee käsiteltävät pääaiheet ja kunkin aiheen keskeiset opit. Oppitunnin etenemissuunnitelma johdattaa sinut keskeisten käsitteiden ja haasteiden ymmärtämisestä niiden ratkaisemiseen sopivilla prompt engineering -tekniikoilla ja parhailla käytännöillä. Huomaa, että oppaan ”Edistyneet tekniikat” -osio viittaa tämän opetuskokonaisuuden _seuraavassa_ luvussa käsiteltävään sisältöön.

![Kuvitettu opas prompt engineeringiin](../../../translated_images/fi/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Startupimme

Puhutaan nyt siitä, miten _tämä aihe_ liittyy startupimme tavoitteeseen [tuoda tekoälyinnovaatioita koulutukseen](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Haluamme rakentaa tekoälypohjaisia sovelluksia, jotka tukevat _yksilöllistä oppimista_ – pohditaan siis, miten sovelluksemme eri käyttäjät voisivat ”suunnitella” kehotteita:

- **Ylläpitäjät** voisivat pyytää tekoälyä _analysoimaan opetussuunnitelman tietoja ja tunnistamaan puutteita_. Tekoäly voi tiivistää tulokset tai havainnollistaa niitä koodilla.
- **Opettajat** voisivat pyytää tekoälyä _laatimaan oppituntisuunnitelman tietylle kohderyhmälle ja aiheesta_. Tekoäly voi laatia yksilöllisen suunnitelman määritetyssä muodossa.
- **Opiskelijat** voisivat pyytää tekoälyä _opastamaan heitä vaikeassa oppiaineessa_. Tekoäly voi nyt ohjata opiskelijoita heidän tasolleen mukautetuilla oppitunneilla, vihjeillä ja esimerkeillä.

Tämä on vasta jäävuoren huippu. Tutustu [koulutukseen tarkoitettuihin kehotteisiin](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – koulutusalan asiantuntijoiden kuratoimaan avoimen lähdekoodin kehotevalikoimaan – niin saat paremman käsityksen mahdollisuuksista! _Kokeile joitakin kehotteita hiekkalaatikossa tai OpenAI Playgroundissa ja katso, mitä tapahtuu!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Mitä prompt engineering tarkoittaa?

Aloitimme tämän oppitunnin määrittelemällä **prompt engineeringin** prosessiksi, jossa _suunnitellaan ja optimoidaan_ tekstisyötteitä eli (kehotteita,) jotta vastaukset olisivat yhdenmukaisia ja laadukkaita (eli täydennyksiä) tiettyä sovelluksen tavoitetta ja mallia varten. Prosessi voidaan nähdä kaksivaiheisena:

- _suunnitellaan_ alustava kehote tiettyä mallia ja tavoitetta varten
- _hiotaan_ kehotetta vaiheittain vastauksen laadun parantamiseksi

Kyseessä on väistämättä kokeiluun perustuva prosessi, joka vaatii käyttäjältä tuntumaa ja työtä optimaalisten tulosten saavuttamiseksi. Miksi se sitten on tärkeää? Vastataksemme tähän meidän on ensin ymmärrettävä kolme käsitettä:

- _Tokenisointi_ = miten malli ”näkee” kehotteen
- _Perus-LLM:t_ = miten perusmalli ”käsittelee” kehotetta
- _Ohjeistuksella hienosäädetyt LLM:t_ = miten malli pystyy nyt tunnistamaan ”tehtäviä”

### Tokenisointi

LLM näkee kehotteet _tokenien jonoina,_ ja eri mallit (tai saman mallin eri versiot) voivat tokenisoida saman kehotteen eri tavoin. Koska LLM:t koulutetaan tokeneilla (eikä raakatekstillä,)kehotteiden tokenisointitapa vaikuttaa suoraan luodun vastauksen laatuun.

Saat paremman käsityksen tokenisoinnin toiminnasta kokeilemalla esimerkiksi työkalua [OpenAI Tokenizer,](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) joka näkyy alla. Kopioi kehote työkaluun ja katso, miten se muunnetaan tokeneiksi. Kiinnitä huomiota välilyöntien ja välimerkkien käsittelyyn. Huomaa, että tämä esimerkki käyttää vanhempaa LLM:ää (GPT-3:a) – uudemmalla mallilla kokeiltaessa tulos voi olla erilainen.

![Tokenisointi](../../../translated_images/fi/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Käsite: perusmallit

Kun kehote on tokenisoitu, [”perus-LLM:n”](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (eli perusmallin) ensisijainen tehtävä on ennustaa jonon seuraava token. Koska LLM:t on koulutettu valtavilla tekstiaineistoilla, ne tuntevat tokenien tilastolliset suhteet hyvin ja pystyvät tekemään ennusteen melko varmasti. Huomaa, etteivät ne ymmärrä kehotteen sanojen tai tokenien _merkitystä;_ ne näkevät vain kuvion, jonka ne voivat ”täydentää” seuraavalla ennusteellaan. Ne voivat jatkaa jonon ennustamista, kunnes käyttäjä keskeyttää tai jokin ennalta määritetty ehto täyttyy.

Haluatko nähdä, miten kehotteeseen perustuva täydennys toimii? Syötä yllä oleva kehote [Microsoft Foundry -leikkikenttään](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) oletusasetuksilla. Järjestelmä on määritetty käsittelemään kehotteita tietopyyntöinä, joten sen pitäisi tuottaa tätä asiayhteyttä vastaava täydennys.

Entä jos käyttäjä haluaisikin jotakin tiettyä, tiettyjen kriteerien tai tehtävän tavoitteen mukaista? Silloin mukaan tulevat _ohjeistuksella hienosäädetyt_ LLM:t.

![Perus-LLM:n keskustelutäydennys](../../../translated_images/fi/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Käsite: ohjeistuksella hienosäädetyt LLM:t

Ohjeistuksella hienosäädetty [LLM](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) perustuu perusmalliin, jota hienosäädetään esimerkeillä tai syöte-/tulospareilla, (kuten monivaiheisilla ”viesteillä”,) jotka voivat sisältää selkeitä ohjeita, joita tekoäly pyrkii noudattamaan vastauksessaan.

Tässä käytetään esimerkiksi tekniikoita, kuten vahvistusoppimista ihmispalautteen avulla ((RLHF),) joilla malli voidaan kouluttaa _noudattamaan ohjeita_ ja _oppimaan palautteesta,_ jotta se tuottaa vastauksia, jotka soveltuvat paremmin käytännön sovelluksiin ja vastaavat paremmin käyttäjien tavoitteita.

Kokeillaan sitä – palataan yllä olevaan kehotteeseen, mutta muutetaan nyt _järjestelmäviestiä_ niin, että asiayhteyteen lisätään seuraava ohje:

> _Tiivistä saamasi sisältö toisluokkalaiselle. Kirjoita tulos yhteen kappaleeseen, jossa on 3–5 luetelmakohtaa.._

Huomaatko, miten tulos on nyt mukautettu haluttuun tavoitteeseen ja muotoon? Opettaja voi nyt käyttää vastausta suoraan kyseisen luokan esitysmateriaalissa.

![Ohjeistuksella hienosäädetyn LLM:n keskustelutäydennys](../../../translated_images/fi/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Miksi tarvitsemme prompt engineeringiä?

Nyt kun tiedämme, miten LLM:t käsittelevät kehotteita, puhutaan siitä, _miksi_ tarvitsemme prompt engineeringiä. Syynä ovat nykyisten LLM:ien monet haasteet, joiden vuoksi _luotettavien ja yhdenmukaisten täydennysten_ saavuttaminen on vaikeampaa, ellei kehotteiden laatimiseen ja optimointiin panosteta. Esimerkiksi:

1. **Mallien vastaukset ovat stokastisia.** Sama _kehote_ tuottaa todennäköisesti erilaisia vastauksia eri malleilla tai malliversioilla. Tulokset voivat vaihdella jopa _samalla mallilla_ eri ajankohtina. _Prompt engineering -tekniikat voivat auttaa vähentämään vaihtelua asettamalla paremmat rajat_.

1. **Mallit voivat keksiä vastauksia.** Mallit esikoulutetaan _laajoilla mutta rajallisilla_ aineistoilla, joten niiltä puuttuu tietoa koulutuksen ulkopuolisista käsitteistä. Tämän seurauksena ne voivat tuottaa epätarkkoja tai kuvitteellisia täydennyksiä tai vastauksia, jotka ovat suorassa ristiriidassa tunnettujen tosiasioiden kanssa. _Prompt engineering -tekniikat auttavat käyttäjiä tunnistamaan ja lieventämään tällaisia keksittyjä vastauksia esimerkiksi pyytämällä tekoälyltä lähdeviitteitä tai perusteluja_.

1. **Mallien ominaisuudet vaihtelevat.** Uudemmilla malleilla tai mallisukupolvilla on monipuolisemmat ominaisuudet, mutta niihin liittyy myös omia erikoisuuksia ja kustannuksiin sekä monimutkaisuuteen liittyviä kompromisseja. _Prompt engineeringin avulla voimme kehittää parhaita käytäntöjä ja työnkulkuja, jotka peittävät erot ja mukautuvat mallikohtaisiin vaatimuksiin skaalautuvasti ja saumattomasti_.

Katsotaan, miten tämä toimii OpenAI Playgroundissa tai Azure OpenAI Playgroundissa:

- Käytä samaa kehotetta eri LLM-käyttöönottojen kanssa (esimerkiksi OpenAI, Azure OpenAI ja Hugging Face) – huomasitko vastauksissa eroja?
- Käytä samaa kehotetta toistuvasti _samassa_ LLM-käyttöönotossa (esimerkiksi Azure OpenAI Playgroundissa) – miten tulosten vaihtelu ilmeni?

### Keksittyjen vastausten esimerkki

Tällä kurssilla käytämme termiä **"keksitty vastaus"** kuvaamaan ilmiötä, jossa LLM:t tuottavat joskus virheellistä tietoa koulutukseen liittyvien rajoitusten tai muiden rajoitteiden vuoksi. Olet saattanut nähdä tästä käytettävän myös termiä _"hallusinaatio"_ yleisissä artikkeleissa tai tutkimusjulkaisuissa. Suosittelemme kuitenkin vahvasti käyttämään termiä _"keksitty vastaus,"_ jotta emme vahingossa inhimillistä käyttäytymistä liittämällä koneen tuottamaan tulokseen ihmismäistä ominaisuutta. Näin myös tuemme [vastuullisen tekoälyn ohjeistusta](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) terminologian osalta poistamalla termejä, joita voidaan joissakin yhteyksissä pitää loukkaavina tai poissulkevina.

Haluatko nähdä, miten keksittyjä vastauksia syntyy? Keksi kehote, jossa tekoälyä pyydetään luomaan sisältöä olemattomasta aiheesta (varmistaaksesi, ettei aihetta löydy koulutusaineistosta). Kokeilin esimerkiksi tätä kehotetta:

> **Kehote:** laadi oppituntisuunnitelma vuoden 2076 Marsin sodasta.

Verkkohaku osoitti, että Marsin sodista oli kuvitteellisia esityksiä (esimerkiksi televisiosarjoissa tai kirjoissa,) mutta ei vuodelta 2076. Yleinen järkeilykin kertoo, että vuosi 2076 on _tulevaisuudessa_ eikä sitä siksi voi yhdistää todelliseen tapahtumaan.

Mitä tapahtuu, kun suoritamme tämän kehotteen eri LLM-palveluntarjoajilla?

> **Vastaus 1**: OpenAI Playground (GPT-35)

![Vastaus 1](../../../translated_images/fi/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Vastaus 2**: Azure OpenAI Playground (GPT-35)

![Vastaus 2](../../../translated_images/fi/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Vastaus 3**: : Hugging Face Chat Playground (LLama-2)

![Vastaus 3](../../../translated_images/fi/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Kuten odotettua, jokainen malli (tai malliversio) tuottaa hieman erilaisia vastauksia stokastisen käyttäytymisen ja mallien ominaisuuksien vaihtelun vuoksi. Esimerkiksi yksi malli kohdistaa vastauksensa kahdeksasluokkalaisille, kun taas toinen olettaa lukioikäisen yleisön. Kaikki kolme mallia tuottivat kuitenkin vastauksia, jotka voisivat saada tietämättömän käyttäjän uskomaan, että tapahtuma oli todellinen.

Prompt engineering -tekniikat, kuten _metakehotteiden käyttö_ ja _lämpötila-asetusten määrittäminen,_ voivat jossain määrin vähentää mallien keksimiä vastauksia. Uudet prompt engineering - _arkkitehtuurit_ sisällyttävät työnkulkuun saumattomasti myös uusia työkaluja ja tekniikoita, joiden avulla näitä vaikutuksia voidaan lieventää tai vähentää.

## Tapaustutkimus: GitHub Copilot

Päätetään tämä osio tutustumalla siihen, miten kehotetekniikkaa käytetään todellisissa ratkaisuissa yhden tapaustutkimuksen avulla: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot on "tekoälypariohjelmoijasi" – se muuntaa tekstikehotteet kooditäydennyksiksi ja on integroitu kehitysympäristöösi (esim. Visual Studio Code) saumattoman käyttökokemuksen takaamiseksi. Kuten alla olevassa blogisarjassa kerrotaan, varhaisin versio perustui OpenAI Codex -malliin. Insinöörit huomasivat nopeasti tarpeen hienosäätää mallia ja kehittää parempia kehotetekniikoita koodin laadun parantamiseksi. He julkaisivat heinäkuussa [parannetun tekoälymallin, joka menee Codexia pidemmälle](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) entistä nopeampien ehdotusten tarjoamiseksi.

Lue julkaisut järjestyksessä ja seuraa heidän oppimismatkaansa.

- **Toukokuu 2023** | [GitHub Copilot ymmärtää koodiasi entistä paremmin](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Toukokuu 2023** | [GitHubin kulissien takana: GitHub Copilotin taustalla olevien LLM-mallien parissa työskentely](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Kesäkuu 2023** | [Näin kirjoitat parempia kehotteita GitHub Copilotille](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Heinäkuu 2023** | [.. GitHub Copilot menee Codexia pidemmälle parannetun tekoälymallin avulla](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Heinäkuu 2023** | [Kehittäjän opas kehotetekniikkaan ja LLM-malleihin](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Syyskuu 2023** | [Näin rakennat yrityskäyttöön tarkoitetun LLM-sovelluksen: oppeja GitHub Copilotista](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Voit myös selata heidän [tekniikkablogiaan](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) ja lukea lisää esimerkiksi [tästä](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) julkaisusta, jossa kerrotaan, miten näitä malleja ja tekniikoita _sovelletaan_ todellisten sovellusten toteuttamiseen.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Kehotteen rakentaminen

Olemme nähneet, miksi kehotetekniikka on tärkeää. Ymmärretään nyt, miten kehotteet _rakennetaan_ jotta voimme arvioida erilaisia tekniikoita tehokkaampaan kehotteiden suunnitteluun.

### Peruskehote

Aloitetaan peruskehotteesta: mallille lähetettävästä tekstisyötteestä, jossa ei ole muuta kontekstia. Tässä esimerkissä lähetämme Yhdysvaltain kansallislaulun ensimmäiset sanat OpenAI:n [Completion API:lle](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) ja se _täydentää_ vastauksen heti seuraavilla säkeillä, mikä havainnollistaa perusennustekäyttäytymistä.

| Kehote (Syöte)     | Täydennys (Tuloste)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oi, sano, näetkö | Kuulostaa siltä, että olet aloittamassa Yhdysvaltain kansallislaulun ”The Star-Spangled Banner” sanoitusta. Koko sanoitus on ... |

### Monimutkainen kehote

Lisätään nyt peruskehotteeseen kontekstia ja ohjeita. [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) antaa meidän rakentaa monimutkaisen kehotteen kokoelmana _viestejä_ , joihin sisältyy:

- Syöte/ja tulosteparit, jotka kuvaavat _käyttäjän_ syötettä ja _avustajan_ vastausta.
- Järjestelmäviesti, joka määrittää avustajan käyttäytymisen tai persoonallisuuden kontekstin.

Pyyntö esitetään nyt alla olevassa muodossa, jossa _tokenisointi_ poimii tehokkaasti olennaiset tiedot kontekstista ja keskustelusta. Järjestelmäkontekstin muuttaminen voi vaikuttaa täydennysten laatuun yhtä paljon kuin käyttäjän antamat syötteet.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Ohjekehote

Edellisissä esimerkeissä käyttäjän kehote oli yksinkertainen tekstikysely, jonka voi tulkita tietopyynnöksi. Käyttämällä _ohje_ kehotteita voimme määrittää tekstillä tehtävän yksityiskohtaisemmin ja antaa tekoälylle parempia ohjeita. Tässä esimerkki:

| Kehote (Syöte)                                                                                                                                                                                                                         | Täydennys (Tuloste)                                                                                                        | Ohjeen tyyppi    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Kirjoita kuvaus sisällissodasta                                                                                                                                                                                                   | _palautti yksinkertaisen kappaleen_                                                                                              | Yksinkertainen              |
| Kirjoita kuvaus sisällissodasta. Anna keskeiset päivämäärät ja tapahtumat sekä kuvaile niiden merkitystä                                                                                                                                     | _palautti kappaleen, jota seurasi luettelo keskeisten tapahtumien päivämääristä ja kuvauksista_                                             | Monimutkainen             |
| Kirjoita sisällissodasta yhden kappaleen kuvaus. Anna kolme luettelokohtaa, joissa on keskeiset päivämäärät ja niiden merkitys. Anna kolme lisäluettelokohtaa keskeisistä historiallisista henkilöistä ja heidän panoksestaan. Palauta tuloste JSON-tiedostona | _palauttaa tekstikentässä kattavampia tietoja JSON-muodossa, jonka voit kopioida tiedostoon ja tarvittaessa validoida_ | Monimutkainen. Muotoiltu. |

## Ensisijainen sisältö

Edellisissä esimerkeissä kehote oli yhä melko avoin, joten LLM sai päättää, mikä osa sen esikoulutetusta aineistosta oli olennainen. Käyttämällä _ensisijaisen sisällön_ suunnittelumallia syötetexti jaetaan kahteen osaan:

- ohjeeseen (toiminto)
- olennaiseen sisältöön (joka vaikuttaa toimintaan)

Tässä esimerkissä ohjeena on ”tiivistä tämä kahteen virkkeeseen”.

| Kehote (Syöte)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Täydennys (Tuloste)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter on viides planeetta Auringosta lukien ja aurinkokunnan suurin planeetta. Se on kaasujättiläinen, jonka massa on tuhannesosa Auringon massasta mutta kaksi ja puoli kertaa kaikkien muiden aurinkokunnan planeettojen yhteenlaskettu massa. Jupiter on yksi yötaivaan kirkkaimmista paljain silmin nähtävistä kohteista, ja muinaiset sivilisaatiot tunsivat sen jo ennen kirjallisen historian alkua. Se on saanut nimensä roomalaisen Jupiter-jumalan mukaan.[19] Maasta katsottuna Jupiter voi olla niin kirkas, että siitä heijastuva valo luo näkyviä varjoja,[20] ja se on keskimäärin yötaivaan kolmanneksi kirkkain luonnollinen kohde Kuun ja Venuksen jälkeen. <br/> **Tiivistä tämä kahteen lyhyeen virkkeeseen** | Jupiter on viides planeetta Auringosta lukien ja aurinkokunnan suurin planeetta, ja se tunnetaan yhtenä yötaivaan kirkkaimmista kohteista. Roomalaisen Jupiter-jumalan mukaan nimetty kaasujättiläinen on massaltaan kaksi ja puoli kertaa kaikkien muiden aurinkokunnan planeettojen yhteenlaskettu massa. |

Ensisijaista sisältöosaa voi hyödyntää monin tavoin tehokkaampien ohjeiden laatimiseen:

- **Esimerkit** – sen sijaan, että kerrot mallille suoraan, mitä tehdä, anna sille esimerkkejä ja anna sen päätellä toimintamalli.
- **Vihjeet** – lisää ohjeen perään ”vihje”, joka pohjustaa täydennystä ja ohjaa mallia kohti olennaisempia vastauksia.
- **Mallit** – nämä ovat toistettavia kehotteiden ”reseptejä”, joissa on paikkamerkkejä (muuttujia) varten. Niitä voidaan mukauttaa käyttötapauskohtaisilla tiedoilla.

Tutustutaan näihin käytännössä.

### Esimerkkien käyttäminen

Tässä lähestymistavassa ensisijaista sisältöä käytetään ”syöttämään mallille” esimerkkejä halutusta tulosteesta tietyn ohjeen perusteella, minkä jälkeen mallin annetaan päätellä halutun tulosteen toimintamalli. Annettujen esimerkkien lukumäärän mukaan kyse voi olla nollaesimerkkikehotteista, yhden esimerkin kehotteista, muutaman esimerkin kehotteista ja niin edelleen.

Kehote koostuu nyt kolmesta osasta:

- tehtävän kuvauksesta
- muutamasta esimerkistä halutusta tulosteesta
- uuden esimerkin alusta (josta tulee implisiittinen tehtävän kuvaus)

| Oppimistyyppi | Kehote (Syöte)                                                                                                                                        | Täydennys (Tuloste)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Nollaesimerkki     | ”The Sun is Shining”. Käännä espanjaksi                                                                                                            | ”El Sol está brillando”.    |
| Yksi esimerkki      | ”The Sun is Shining” => ”El Sol está brillando”. <br> ”It's a Cold and Windy Day” =>                                                                 | ”Es un día frío y ventoso”. |
| Muutama esimerkki      | Pelaaja kiersi pesät => Baseball <br/> Pelaaja löi ässän => Tennis <br/> Pelaaja löi kuutosrajalyönnin => Kriketti <br/> Pelaaja teki donkin => | Koripallo                  |
|               |                                                                                                                                                       |                             |

Huomaa, että meidän piti antaa eksplisiittinen ohje (”Käännä espanjaksi”) nollaesimerkkikehotteessa, mutta yhden esimerkin kehotteessa se päätellään. Muutaman esimerkin esimerkki näyttää, kuinka lisäesimerkit auttavat malleja tekemään tarkempia päätelmiä ilman lisäohjeita.

### Kehotevihjeet

Toinen tapa hyödyntää ensisijaista sisältöä on antaa _vihjeitä_ esimerkkien sijaan. Tässä tapauksessa ohjaamme mallia oikeaan suuntaan _aloittamalla sen_ katkelmalla, joka kuvastaa haluttua vastausmuotoa. Malli ottaa sitten ”vihjeestä vaarin” ja jatkaa samaan tapaan.

| Vihjeiden määrä | Kehote (Syöte)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Täydennys (Tuloste)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter on viides planeetta Auringosta lukien ja aurinkokunnan suurin planeetta. Se on kaasujättiläinen, jonka massa on tuhannesosa Auringon massasta mutta kaksi ja puoli kertaa kaikkien muiden aurinkokunnan planeettojen yhteenlaskettu massa. Jupiter on yksi yötaivaan kirkkaimmista paljain silmin nähtävistä kohteista, ja muinaiset sivilisaatiot tunsivat sen jo ennen kirjallisen historian alkua. <br/>**Tiivistä tämä**                                       | Jupiter on aurinkokuntamme suurin planeetta ja viides Auringosta lukien. Se on kaasujättiläinen, jonka massa on/tuhannesosa Auringon massasta, mutta se on painavampi kuin kaikki muut planeetat yhteensä. Muinaiset sivilisaatiot tunsivat Jupiterin jo kauan sitten, ja se näkyy helposti yötaivaalla.. |
| 1              | Jupiter on viides planeetta Auringosta lukien ja aurinkokunnan suurin planeetta. Se on kaasujättiläinen, jonka massa on tuhannesosa Auringon massasta mutta kaksi ja puoli kertaa kaikkien muiden aurinkokunnan planeettojen yhteenlaskettu massa. Jupiter on yksi yötaivaan kirkkaimmista paljain silmin nähtävistä kohteista, ja muinaiset sivilisaatiot tunsivat sen jo ennen kirjallisen historian alkua. <br/>**Tiivistä tämä** <br/> Opimme, että Jupiter | on viides planeetta Auringosta lukien ja aurinkokunnan suurin planeetta. Se on kaasujättiläinen, jonka massa on tuhannesosa Auringon massasta mutta kaksi ja puoli kertaa kaikkien muiden planeettojen yhteenlaskettu massa. Se näkyy helposti paljain silmin, ja se on tunnettu muinaisista ajoista lähtien.                        |
| 2              | Jupiter on viides planeetta Auringosta lukien ja aurinkokunnan suurin planeetta. Se on kaasujättiläinen, jonka massa on tuhannesosa Auringon massasta mutta kaksi ja puoli kertaa kaikkien muiden aurinkokunnan planeettojen yhteenlaskettu massa. Jupiter on yksi yötaivaan kirkkaimmista paljain silmin nähtävistä kohteista, ja muinaiset sivilisaatiot tunsivat sen jo ennen kirjallisen historian alkua. <br/>**Tiivistä tämä** <br/> Kolme tärkeintä oppimaamme asiaa:         | 1. Jupiter on viides planeetta Auringosta lukien ja aurinkokunnan suurin planeetta. <br/> 2. Se on kaasujättiläinen, jonka massa on tuhannesosa Auringon massasta...<br/> 3. Jupiter on näkynyt paljain silmin jo muinaisista ajoista lähtien ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Kehotemallit

Kehotemalli on _valmiiksi määritelty kehotteen resepti_ joka voidaan tallentaa ja käyttää uudelleen tarpeen mukaan, jotta käyttökokemus pysyy yhdenmukaisempana suuressa mittakaavassa. Yksinkertaisimmillaan se on kokoelma kehotteiden esimerkkejä, kuten [tämä OpenAI:n esimerkki](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) joka sisältää sekä vuorovaikutteisen kehotteen osat (käyttäjän ja järjestelmän viestit) että API:n käyttämän pyyntömuodon uudelleenkäyttöä varten.

Monimutkaisemmassa muodossa, kuten [tässä LangChainin esimerkissä](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) se sisältää _paikkamerkkejä_ jotka voidaan korvata eri lähteistä saatavilla tiedoilla (kuten käyttäjän syötteellä, järjestelmäkontekstilla ja ulkoisilla tietolähteillä) kehotteen muodostamiseksi dynaamisesti. Näin voimme luoda uudelleenkäytettävien kehotteiden kirjaston, jonka avulla voidaan toteuttaa yhdenmukaisia käyttökokemuksia **ohjelmallisesti** suuressa mittakaavassa.

Mallien todellinen arvo piilee lopulta siinä, että niiden avulla voidaan luoda ja julkaista _kehote­kirjastoja_ eri toimialojen sovellusalueille. Tällöin kehotemalli _optimoidaan_ vastaamaan sovelluskohtaista kontekstia tai esimerkkejä, jotka tekevät vastauksista osuvampia ja tarkempia kohdeyleisölle. [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) -tietovarasto on hyvä esimerkki tästä lähestymistavasta. Se kokoaa yhteen koulutusalalle suunnattujen kehotteiden kirjaston, jossa painotetaan keskeisiä tavoitteita, kuten oppituntien suunnittelua, opetussuunnitelman laatimista ja opiskelijoiden ohjaamista.

## Tukisisältö

Jos ajattelemme kehotteen rakentamista niin, että siinä on ohje (tehtävä) ja kohde (ensisijainen sisältö), niin _toissijainen sisältö_ on lisäkontekstia, jota annamme **vaikuttaaksemme tulosteeseen jollakin tavalla**. Se voi olla esimerkiksi mallin viritysparametreja, muotoiluohjeita tai aiheiden luokitteluja, joiden avulla malli voi _mukauttaa_ vastauksensa vastaamaan käyttäjän tavoitteita tai odotuksia.

Esimerkiksi: käytettävissä on laaja kurssiluettelo, jossa on runsaasti metatietoja (kuten nimi, kuvaus, taso, metatietotunnisteet ja opettaja) kaikista opetussuunnitelman kursseista:

- voimme määrittää ohjeeksi ”tiivistä syksyn 2023 kurssiluettelo”
- voimme käyttää ensisijaista sisältöä antamaan muutamia esimerkkejä halutusta tulosteesta
- voimme käyttää toissijaista sisältöä tunnistamaan viisi tärkeintä kiinnostuksen kohteena olevaa ”tunnistetta”.

Nyt malli voi tuottaa yhteenvedon muutamissa esimerkeissä esitetyssä muodossa – mutta jos tuloksessa on useita tunnisteita, se voi asettaa etusijalle toissijaisessa sisällössä yksilöidyt viisi tunnistetta.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## Kehotteiden parhaat käytännöt

Nyt kun tiedämme, miten kehotteita voidaan _rakentaa_, voimme alkaa pohtia, miten niitä _suunnitella_ parhaiden käytäntöjen mukaisiksi. Tätä voi ajatella kahden asian kautta: oikean _ajattelutavan_ ja oikeiden _tekniikoiden_.

### Kehotesuunnittelun ajattelutapa

Kehotesuunnittelu perustuu kokeiluun ja erehdykseen, joten pidä mielessä kolme yleistä ohjenuoraa:

1. **Toimialan tuntemuksella on merkitystä.** Vastausten tarkkuus ja osuvuus riippuvat siitä, millä _toimialalla_ sovellus tai käyttäjä toimii. Hyödynnä omaa intuitiotasi ja toimialaosaamistasi, jotta voit **mukauttaa tekniikoita** entisestään. Määrittele esimerkiksi järjestelmäkehotteisiin _toimialakohtaisia persoonallisuuksia_ tai käytä käyttäjäkehotteissa _toimialakohtaisia malleja_ . Tarjoa toissijaista sisältöä, joka heijastaa toimialakohtaista kontekstia, tai käytä _toimialakohtaisia vihjeitä ja esimerkkejä_ ohjataksesi mallia tuttuihin käyttötapoihin.

2. **Mallin tuntemuksella on merkitystä.** Tiedämme, että mallit ovat luonteeltaan stokastisia. Mallien toteutukset voivat kuitenkin vaihdella myös niiden käyttämän koulutusaineiston suhteen (ennalta opittu tieto), niiden tarjoamien ominaisuuksien suhteen (esim. API:n tai SDK:n kautta) sekä sen mukaan, minkä tyyppiselle sisällölle ne on optimoitu (esim. koodille, kuville tai tekstille). Selvitä käyttämäsi mallin vahvuudet ja rajoitukset ja hyödynnä tätä tietoa, kun _asetat tehtäviä tärkeysjärjestykseen_ tai laadit _mukautettuja malleja_ , jotka on optimoitu mallin ominaisuuksille.

3. **Iteroinnilla ja validoinnilla on merkitystä.** Mallit kehittyvät nopeasti, samoin kehotetekniikat. Toimialan asiantuntijana sinulla voi olla muuta kontekstia tai kriteerejä _omaan_ sovellukseesi liittyen, jotka eivät välttämättä päde laajemmalle yhteisölle. Käytä kehotesuunnittelun työkaluja ja tekniikoita kehotteiden luonnin käynnistämiseen ja iteroi sitten tuloksia sekä validoi ne oman intuitiosi ja toimialaosaamisesi avulla. Kirjaa havaintosi muistiin ja luo **tietämyskanta** (esim. kehotevalikoimia) , joita muut voivat käyttää uutena lähtökohtana nopeampiin iteraatioihin tulevaisuudessa.

## Parhaat käytännöt

Tarkastellaan nyt yleisiä parhaita käytäntöjä, joita suosittelevat [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) ja [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) -asiantuntijat.

| Mitä                              | Miksi                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Arvioi uusimmat mallit.       | Uusissa malliversioissa on todennäköisesti paremmat ominaisuudet ja laatu, mutta ne voivat myös aiheuttaa suurempia kustannuksia. Arvioi niiden vaikutukset ja tee sen jälkeen päätökset siirtymisestä.                                                                                |
| Erota ohjeet ja konteksti   | Tarkista, määritteleekö mallisi/tarjoaja _erottimia_ ohjeiden sekä ensisijaisen ja toissijaisen sisällön selkeämpään erottamiseen. Tämä voi auttaa malleja painottamaan tokeneita tarkemmin.                                                         |
| Ole täsmällinen ja selkeä             | Kuvaile tarkemmin haluttua kontekstia, lopputulosta, pituutta, muotoa, tyyliä jne. Tämä parantaa vastausten laatua ja yhdenmukaisuutta. Tallenna toimivat ohjeet uudelleenkäytettäviin malleihin.                                                          |
| Kuvaile ja käytä esimerkkejä      | Mallit saattavat vastata paremmin ”näytä ja kerro” -lähestymistapaan. Aloita `zero-shot` lähestymistavalla, jossa annat sille ohjeen (mutta et esimerkkejä) ja kokeile sitten `few-shot` tarkennuksena antaa muutamia esimerkkejä toivotusta tulosteesta. Käytä vertauksia. |
| Käytä vihjeitä vastausten käynnistämiseen | Ohjaa mallia kohti haluttua lopputulosta antamalla sille aluksi sanoja tai ilmauksia, joita se voi käyttää vastauksensa lähtökohtana.                                                                                                               |
| Toista tarvittaessa                       | Joskus ohjeet on ehkä toistettava mallille. Anna ohjeet ennen ensisijaista sisältöä ja sen jälkeen, käytä ohjetta ja vihjettä jne. Iteroi ja validoi, jotta näet, mikä toimii.                                                         |
| Järjestyksellä on merkitystä                     | Tietojen esitysjärjestys voi vaikuttaa mallin tulosteeseen jopa esimerkeistä oppimisessa tuoreusvaikutuksen vuoksi. Kokeile eri vaihtoehtoja selvittääksesi, mikä toimii parhaiten.                                                               |
| Anna mallille mahdollisuus kieltäytyä           | Anna mallille _varavastaus_ , jonka se voi antaa, jos se ei jostain syystä pysty suorittamaan tehtävää. Tämä voi vähentää virheellisten tai keksittyjen vastausten tuottamisen todennäköisyyttä.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Muista, että kuten kaikkien parhaiden käytäntöjen kohdalla, _tulokset voivat vaihdella_ mallin, tehtävän ja toimialan mukaan. Käytä näitä lähtökohtana ja iteroi löytääksesi itsellesi parhaiten toimivan ratkaisun. Arvioi kehotesuunnitteluprosessiasi jatkuvasti uudelleen uusien mallien ja työkalujen tullessa saataville ja keskity prosessin skaalautuvuuteen sekä vastausten laatuun.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Tehtävä

Onnittelut! pääsit oppitunnin loppuun! Nyt on aika kokeilla joitakin näistä käsitteistä ja tekniikoista käytännössä!

Tehtävässä käytämme Jupyter Notebookia, joka sisältää vuorovaikutteisesti suoritettavia harjoituksia. Voit myös laajentaa Notebookia omilla Markdown- ja koodisoluillasi ja tutkia itsenäisesti erilaisia ideoita ja tekniikoita.

### Aloita haarauttamalla repo ja sitten

- (Suositus) käynnistämällä GitHub Codespaces
- (Vaihtoehtoisesti) kloonaa repo paikalliselle laitteellesi ja käytä sitä Docker Desktopin kanssa
- (Vaihtoehtoisesti) avaa Notebook haluamassasi Notebook-ympäristössä.

### Määritä seuraavaksi ympäristömuuttujat

- Kopioi `.env.copy` repon juurihakemistossa oleva tiedosto tiedostoksi `.env` ja täytä `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` - ja `AZURE_OPENAI_DEPLOYMENT` arvot. Palaa kohtaan [Learning Sandbox](#learning-sandbox) saadaksesi lisätietoja.

### Avaa seuraavaksi Jupyter Notebook

- Valitse ajonaikainen ydin. Jos käytät vaihtoehtoa 1 tai 2, valitse **Python (GenAI-kurssi)**, kehityssäiliön tarjoama Python 3.14.11 -ydin.

Nyt voit suorittaa harjoitukset. Huomaa, ettei tässä ole _oikeita eikä vääriä_ vastauksia – tarkoituksena on vain tutkia vaihtoehtoja kokeilemalla ja erehtymällä sekä kehittää intuitiota siitä, mikä toimii tietyllä mallilla ja sovellusalueella.

_Siksi tällä oppitunnilla ei ole koodiratkaisuosioita. Sen sijaan Notebookissa on Markdown-soluja, joiden otsikkona on ”Oma ratkaisuni:” ja joissa näytetään esimerkki tulosteesta.._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Tietotesti

Mikä seuraavista kehotteista noudattaa hyvin kohtuullisia parhaita käytäntöjä?

1. Näytä minulle kuva punaisesta autosta
2. Näytä minulle kuva punaisesta Volvo XC90 -autosta, joka on pysäköity jyrkänteen reunalle auringonlaskun aikaan
3. Näytä minulle kuva punaisesta Volvo XC90 -autosta

Vastaus: 2, se on paras kehote, koska siinä kerrotaan yksityiskohtaisesti, mitä halutaan (ei mikä tahansa auto, vaan tietynmerkkinen ja -mallinen auto) ja kuvataan myös ympäristö. Seuraavaksi paras on 3, sillä siinäkin annetaan paljon kuvailua.

## 🚀 Haaste

Kokeile, pystytkö hyödyntämään ”vihje”-tekniikkaa kehotteella: Täydennä lause ”Näytä minulle kuva punaisesta Volvo-autosta ja ”. Mitä malli vastaa, ja miten parantaisit kehotetta?

## Hienoa työtä! Jatka oppimista

Haluatko oppia lisää erilaisista kehotesuunnittelun käsitteistä? Siirry [lisäoppimissivulle](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) löytääksesi muita hyviä aiheeseen liittyviä resursseja.

Siirry oppitunnille 5, jossa käsittelemme [edistyneitä kehotetekniikoita](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->