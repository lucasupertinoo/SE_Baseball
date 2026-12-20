"""
PROCEDIMENTO PER SVOLGERE UN TEMA D'ESAME SIMILE:

1. Leggere bene il README tutto e poi focussarsi sul punto 1: prendersi due appunti (se si riesce prima di iniziare la prova
   sperando di aver settato il PC velocissimamente) e capire che cosa ti hanno già implementato: evita magari di cambiare i
   nomi alle funzioni già implementate e prendi tutto quello che ti serve dal file "Struttura Esame" che ha già lo scheletro
   impostato ma vuoto: in questo modo non ti confondi.
   Se ti mancano le varie funzioni prendile nel file del settore corrispondente in base al punto di lavoro.

2. Capisci dal testo del README sia di punto 1 e 2 quali tabelle e quali dati ti serviranno: di lì prova a creare le
   classi nuove magari con una tecnica ORM o provando ancora a collegarle. Se vedi che ti servono degli attributi aggiuntivi
   fai che aggiungerli; se vedi che ti servono delle classi che non hanno un corrispettivo nel DB ma che uniscono roba, aggiungile.
   Può essere utile magari fare classi più piatte e poi collegarle con un dizionario nel model.
   Esplora poi il DB per capire i dati e i tipi di dato

3. Opta per un metodo di lavoro orizzontale: raduna magari i punti di ogni esercizio che sono simili e implementali 1 o 2
   alla volta. Non fare prima tutto il dao, poi model ecc... ma parti con il primo pezzettino del dao e poi salta subito in
   orizzontale agli altri file sfruttando lo split dello schermo.
   Per ogni sottoblocchetto dell'esercizio 1 lavora in parallelo con DAO + MODEL ; MODEL + CONTROLLER ; eventualmente VIEW

4. Ogni file parla con quello sotto di lui tranne il controller che parla anche con la view.
   Il DAO si occupa esclusivamente delle query al DB.
   Il MODEL contiene funzioni che prendono i dati dal DAO, altre che creano il grafo, altre che interrogano il grafo, ricorsive.
   Il CONTROLLER ci sono funzioni che popolano i widget della view, che reagiscono ai click della view, che fanno i controlli
      di validità sui dati provenienti dalla view e dal model. Il controller chiama i vari alert.
   La VIEW ha tutta la struttura visiva dell'app finale.

5. Prova il punto 1 che funzioni perfettamente utilizzando gli output forniti d'esempio per vedere che coincidano: metti anche
   valori palesemente non corretti per capire se riesci a intercettare tutte le eccezioni. Controlla di aver intercettato
   tutte le eccezioni e tutti gli errori.

6. Focus sul punto 2: leggilo tutto quanto in blocco e implementalo in blocco unico.
   Si lavora praticamente solo nel model e si mette una funzioncina nel controller con piccoli ritocchi eventuali in
   dao e view.

7. Mi segno i punti principali della ricorsione ed i vari vincoli. Successivamente implemento le due funzioni nel model per
   poi proseguire ed implementare l'handler del controller. Al massimo poi faccio gli ultimi ritocchi alla view ed in corso
   d'opera al dao se mi servono.

8. Nella ricorsione il model la implementa tutta la ricorsione e droppa solo gli elementi che devono poi essere raccolti dal
   controller per essere droppati alla view. Usa sempre la struttura di base di ogni ricorsione e poi preleva dal file che ti
   mette le varie casistiche i vari elementi utili per l'implementazione corretta

9. Testo questa seconda parte con gli output già generati e faccio attenzione che tutto funzioni e che abbia intercettato
   nuovamente tutti gli errori possibili. Provo poi tutto quanto il programma insieme organicamente e tocco le ultime robe.


"""