"""Point d'entrée en ligne de commande du package."""

from .rapport import executer


def principal() -> None:
    """Charge ``donnees`` et écrit les rapports dans ``sorties``.

    Returns:
        ``None``.
    """
    executer("donnees", "sorties")


if __name__ == "__main__":
    principal()
