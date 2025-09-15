def tabulate_dict_data(data):
    from tabulate import tabulate
    print(tabulate(
        data,
        headers="keys",
        tablefmt="grid",
        numalign="right",
        stralign="left",
        missingval="N/A",
        showindex=True,
        floatfmt="+,.2f"
    ))