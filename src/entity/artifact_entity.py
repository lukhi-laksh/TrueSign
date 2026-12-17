from dataclasses import dataclass

# Data Injetion Artifacts

@dataclass
class DataInjestionArtifacts:
    dataset_path: str 

    def to_dict(self):
        return self.__dict__