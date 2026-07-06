from argparse import ArgumentParser
from datetime import datetime
from gastos_core import (
    cargar_gastos,
    guardar_gastos,
    agregar_gasto,
    resumen_por_categoria,
    resumen_general,
)


DEFAULT_DB = "gastos.json"
CATEGORIAS_VALIDAS = ["comida", "transporte", "ocio", "casa", "salud"]

def filtrar_gastos(gastos, categoria=None, desde=None, hasta=None):
    """Filtra la lista de gastos por categoría y rango de fechas (incluyentes)."""
    res = []
    for g in gastos:
        fecha = g.get("fecha")
        cat = g.get("categoria", "").lower()

        # Filtrar por categoría
        if categoria and cat != categoria.lower():
            continue

        # Filtrar por fecha desde/hasta
        if desde and fecha < desde:
            continue
        if hasta and fecha > hasta:
            continue

        res.append(g)
    return res



def cmd_agregar(args):
    # Validar fecha formato YYYY-MM-DD
    try:
        datetime.strptime(args.fecha, "%Y-%m-%d")
    except ValueError:
        print(f"Fecha inválida: {args.fecha}. Usa formato YYYY-MM-DD (ej: 2026-06-24).")
        return

    # Validar categoría
    cat = args.categoria.lower()
    if cat not in CATEGORIAS_VALIDAS:
        print(f"Categoría inválida: {args.categoria}")
        print("Categorías válidas:", ", ".join(CATEGORIAS_VALIDAS))
        return

    gastos = cargar_gastos(args.archivo)
    gastos = agregar_gasto(
        gastos,
        fecha=args.fecha,
        categoria=cat,
        descripcion=args.descripcion,
        monto=args.monto,
    )
    guardar_gastos(gastos, args.archivo)
    print("Gasto agregado.")

def cmd_listar(args):
    gastos = cargar_gastos(args.archivo)
    if not gastos:
        print("No hay gastos registrados.")
        return

    gastos = filtrar_gastos(
        gastos,
        categoria=args.categoria,
        desde=args.desde,
        hasta=args.hasta,
    )

    if not gastos:
        print("No hay gastos que coincidan con el filtro.")
        return

    for g in gastos:
        print(f"{g['fecha']} | {g['categoria']:12} | {g['monto']:8.2f} | {g['descripcion']}")



def cmd_resumen(args):
    gastos = cargar_gastos(args.archivo)
    if not gastos:
        print("No hay gastos registrados.")
        return

    gastos = filtrar_gastos(
        gastos,
        categoria=args.categoria,
        desde=args.desde,
        hasta=args.hasta,
    )

    if not gastos:
        print("No hay gastos que coincidan con el filtro.")
        return

    rg = resumen_general(gastos)
    rc = resumen_por_categoria(gastos)

    print("=== Resumen general ===")
    print(f"Número de gastos: {rg['n_gastos']}")
    print(f"Total: {rg['total']:.2f}")
    print(f"Promedio por gasto: {rg['promedio']:.2f}\n")

    print("=== Por categoría ===")
    for cat, total in rc.items():
        print(f"{cat:12}: {total:.2f}")


def build_parser() -> ArgumentParser:
    p = ArgumentParser(prog="gastos")
    sub = p.add_subparsers(dest="cmd", required=True)

    # subcomando agregar
    pa = sub.add_parser("agregar", help="Agregar un gasto")
    pa.add_argument("--archivo", "-f", default=DEFAULT_DB, help="Archivo de datos (JSON)")
    pa.add_argument("--fecha", required=True, help="Fecha YYYY-MM-DD")
    pa.add_argument("--categoria", required=True, help="Categoría del gasto (comida, transporte, etc.)")
    pa.add_argument("--descripcion", "-d", default="", help="Descripción")
    pa.add_argument("--monto", type=float, required=True, help="Monto del gasto")
    pa.set_defaults(func=cmd_agregar)

       # subcomando listar
    pl = sub.add_parser("listar", help="Listar gastos")
    pl.add_argument("--archivo", "-f", default=DEFAULT_DB, help="Archivo de datos (JSON)")
    pl.add_argument("--categoria", help="Filtrar por categoría")
    pl.add_argument("--desde", help="Filtrar desde fecha YYYY-MM-DD")
    pl.add_argument("--hasta", help="Filtrar hasta fecha YYYY-MM-DD")
    pl.set_defaults(func=cmd_listar)


    # subcomando resumen
    pr = sub.add_parser("resumen", help="Mostrar resumen de gastos")
    pr.add_argument("--archivo", "-f", default=DEFAULT_DB, help="Archivo de datos (JSON)")
    pr.add_argument("--categoria", help="Filtrar por categoría")
    pr.add_argument("--desde", help="Filtrar desde fecha YYYY-MM-DD")
    pr.add_argument("--hasta", help="Filtrar hasta fecha YYYY-MM-DD")
    pr.set_defaults(func=cmd_resumen)

    return p


def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

