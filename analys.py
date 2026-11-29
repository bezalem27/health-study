import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt


def beskrivande_statistik(data, kolumner):
    """Beräkna medelvärde, median, minimum och maximum."""
    return data[kolumner].agg(["mean", "median", "min", "max"])


class HealthAnalyzer:
    """Hantera hälsostudiens data, statistik, grafer och regression."""

    def __init__(self, data):
        """Spara tabellen som ska analyseras."""
        self.data = data

    def statistik(self, kolumner):
        """Returnera beskrivande statistik för valda kolumner."""
        return beskrivande_statistik(self.data, kolumner)

    def visa_samband(self, x, y, x_text, y_text):
        """Visa två variabler med regressionslinje och histogram."""
        graf = sns.jointplot(
            data=self.data,
            x=x,
            y=y,
            kind="reg",
            color="teal",
            joint_kws={
                "ci": None,
                "scatter_kws": {"alpha": 0.4}
            }
        )
        graf.set_axis_labels(x_text, y_text)
        plt.show()
        return graf

    def regression(self, forklarande, mal):
        """Beräkna intercept och koefficienter med minsta kvadratmetoden."""
        data = self.data[forklarande + [mal]].dropna()

        X = np.column_stack([
            np.ones(len(data)),
            data[forklarande].to_numpy()
        ])
        y = data[mal].to_numpy()

        return np.linalg.lstsq(X, y, rcond=None)[0]


    def visa_pca(self, kolumner):
        """Visa PCA-vikter och deltagarnas positioner i PC1 och PC2."""

        # Välj kompletta rader och standardisera värdena.
        data = self.data[kolumner].dropna()
        Z = ((data - data.mean()) / data.std(ddof=0)).to_numpy()

        # Beräkna PCA och andelen variation.
        _, s, riktningar = np.linalg.svd(Z, full_matrices=False)
        andel = s**2 / np.sum(s**2)

        print(f"PC1 och PC2 fångar tillsammans {andel[:2].sum():.1%}.")

        # Skapa en tabell med variablernas vikter.
        vikter = pd.DataFrame(
            riktningar[:2].T,
            index=kolumner,
            columns=["PC1", "PC2"]
        )

        # Beräkna deltagarnas positioner och rita grafen.
        positioner = Z @ riktningar[:2].T

        plt.figure(figsize=(8, 6))
        plt.scatter(
            positioner[:, 0],
            positioner[:, 1],
            alpha=0.5,
            color="teal"
        )
        plt.xlabel(f"PC1 ({andel[0]:.1%})")
        plt.ylabel(f"PC2 ({andel[1]:.1%})")
        plt.title("Mönster i hälsostudiens data")
        plt.show()

        return vikter
