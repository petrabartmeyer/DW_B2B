"""
Pipeline module for DW_B2B
"""
class B2BPipeline:
    def __init__(self, source: str, target: str):
        self.source = source
        self.target = target

    def run(self, validate: bool = True, overwrite: bool = False):
        print(f"Running pipeline from {self.source} to {self.target}")
