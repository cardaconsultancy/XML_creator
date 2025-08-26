# main.py
import xml_generator as xg

def run_all_generators():
    """Runs all defined XML generator functions to create one of each file."""
    print("--- Starting XML Generation ---")
    for name, func in xg.ALL_GENERATORS.items():
        print(f"Generating WOK_{name}...")
        func()
    print("--- XML Generation Complete ---")

if __name__ == "__main__":
    run_all_generators()