import importlib.util
import importlib.metadata


def check_dependency(package, description):
    if importlib.util.find_spec(package):
        print(f"[OK] {package} ({importlib.metadata.version(package)}) "
              f" - {description}"
              )
        return True
    else:
        print(f"[MISSING] {package}")
        return False


def main():
    print("LOADING STATUS: Loading programs. . .")
    print()
    print("Checking dependencies:")
    numpy_ok = check_dependency("numpy", "Numerical computation ready")
    pandas_ok = check_dependency("pandas", "Data manipulation ready")
    matplotlib_ok = check_dependency("matplotlib", "Visualization ready")
    if numpy_ok and pandas_ok and matplotlib_ok:
        numpy = importlib.import_module("numpy")  # donnees numpy
        data = numpy.random.rand(1000)
        pandas = importlib.import_module("pandas")  # donnees pandas
        df = pandas.DataFrame(data)
        average = df.mean().iloc[0]
        mini = df.min().iloc[0]
        maxi = df.max().iloc[0]
        print()
        print("Analyzing Matrix data...")
        print("Processing 1000 data points...")
        print("Generating visualization...")
        print()
        print(f"Average Matrix value: {average}")
        print(f"Max Matrix value: {maxi}")
        print(f"Min Matrix value: {mini}")
        pyplot = importlib.import_module("matplotlib.pyplot")  # donnees pyplot
        pyplot.plot(data)
        pyplot.savefig("matrix_analysis.png")
        print("Analysis complete!")
        print("Results saved to: matrix_analysis.png")

        return True
    else:
        print("To install dependencies with pip:")
        print("pip install -r requirements.txt")
        print()
        print("To install dependencies with Poetry:")
        print("poetry install")
        return False


if __name__ == '__main__':
    main()
