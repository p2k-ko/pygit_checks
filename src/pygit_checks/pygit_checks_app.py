from pathlib import Path
from typer import Typer
from git import Repo
from rich import print
app = Typer()

@app.command()
def start():
    pass

@app.command()
def stop():
    pass

@app.command()
def validate():
    repo = Repo(Path("."))
    print(repo.active_branch)  # Welches ist der aktuelle branch
    print(repo.branches)       # Welche branches existieren aktuell -> Leere Liste aktuell noch keine Commits
    print(repo.is_dirty())       # Zeigt an ob es noch nicht committeded Änderungen gibt    
    assert not repo.bare
    

def main():
    app()

if __name__ == "__main__":
    main()