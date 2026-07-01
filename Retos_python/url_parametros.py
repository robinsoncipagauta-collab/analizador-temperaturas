def discovery_parameters(url):
    if(url.find("?")>0):
        url_pareameters = url.split ("?")
        parameter_value = url_pareameters[1].split("&")
        for parameter in parameter_value:
            total_values = parameter.split("=")
            value = total_values[1]
            print(value)
    else:
        print("no tiene parametros")

discovery_parameters("https://retosdeprogramacion.com?year=2023&challenge=0")
discovery_parameters("https://www.google.com/")