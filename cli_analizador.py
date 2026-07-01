from argparse import ArgumentParser
import csv
import os
from analizador import (leer_csv, parsear_floats, calcular_estadisticas,
                        imprimir_resultados, guardar_resumen)

def cmd_analizar(args):
    lineas = leer_csv(args.archivo)
    vals, invalidas = parsear_floats(lineas)
    stats = calcular_estadisticas(vals)
    imprimir_resultados(stats, invalidas)
    if args.guardar:
        out = args.salida or "resumen.json"
        if args.formato == "json":
            guardar_resumen(stats, invalidas, path=out)
        else:
            with open(out, "w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["count","min","max","mean","median","above_mean","invalidas"])
                writer.writerow([stats["count"], stats["min"], stats["max"], stats["mean"], stats["median"], stats["above_mean"], invalidas])
        print(f"Resumen guardado en '{out}'")

def cmd_historial(args):
    hist_path = args.archivo_hist
    if args.subcmd == "guardar":
        lineas = leer_csv(args.archivo)
        vals, _ = parsear_floats(lineas)
        mode = "a" if args.append else "w"
        with open(hist_path, mode, encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            if mode == "w":
                writer.writerow(["temp"])
            for v in vals:
                writer.writerow([v])
        print(f"Historial actualizado: {hist_path}")
    elif args.subcmd == "listar":
        if not os.path.exists(hist_path):
            print("No existe historial:", hist_path)
            return
        with open(hist_path, "r", encoding="utf-8") as f:
            print(f.read())

def build_parser():
    p = ArgumentParser(prog="cli_analizador")
    sp = p.add_subparsers(dest="cmd", required=True)

    a = sp.add_parser("analizar", help="Analizar CSV de temperaturas")
    a.add_argument("-a","--archivo", default="temperaturas.csv")
    a.add_argument("--guardar", action="store_true")
    a.add_argument("--salida","-o")
    a.add_argument("--formato", choices=("json","csv"), default="json")
    a.set_defaults(func=cmd_analizar)

    h = sp.add_parser("historial", help="Operaciones sobre historial")
    hsub = h.add_subparsers(dest="subcmd", required=True)
    hg = hsub.add_parser("guardar", help="Guardar lecturas al historial")
    hg.add_argument("-a","--archivo", default="temperaturas.csv")
    hg.add_argument("--archivo-hist", default="historial.csv")
    hg.add_argument("--append", action="store_true")
    hg.set_defaults(func=cmd_historial)

    hl = hsub.add_parser("listar", help="Listar historial")
    hl.add_argument("--archivo-hist", default="historial.csv")
    hl.set_defaults(func=cmd_historial)

    return p

def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
