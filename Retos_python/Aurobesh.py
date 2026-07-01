def traductor(texto_traductor):

    auobesh = {"a":"aurek", "b":"besh", "c":"cresh", "d":"dorn", "e":"esk", "f":"forn",
                  "g":"grek", "h":"herf", "i":"isk", "j":"jenth", "k":"krill", "l":"leth",
                  "m":"mern", "n":"nern", "o":"osk", "p":"peth", "q":"qek", "r":"resh",
                  "s":"senth", "t":"trill", "u":"usk", "v":"vev", "w":"wesk", "x":"xesh",
                  "y":"yirt", "z":"zerek"}
    Castellano = {'aurek': 'a', 'besh': 'b',  'cresh': 'c', 'dorn': 'd',  'esk': 'e', 'forn': 'f', 'grek': 'g', 'herf': 'h',
              'isk': 'i',  'jenth': 'j',  'krill': 'k',  'leth': 'l',  'merm': 'm',  'nern': 'n',  'osk': 'o',  'peth': 'p',
              'qek': 'q',  'resh': 'r',  'senth': 's', 'trill': 't',  'usk': 'u', 'vev': 'v',  'wesk': 'w',
              'xesh': 'x', 'yirt': 'y', 'zerek': 'z'}

    oracion = ''
   
    texto_aurobecn =''

    for forma in texto_traductor:
        if forma == ' ':
            texto_aurobecn += ' '
        else:
           try: 
            texto_aurobecn += auobesh[forma.lower()] 
           except KeyError:
              texto_aurobecn += '????'
    return texto_aurobecn

texto_aurobec = input("Entra el texto a traducir al Castellano: ")
print(traductor(texto_aurobec))


