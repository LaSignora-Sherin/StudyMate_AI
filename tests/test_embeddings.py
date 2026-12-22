
import unittest
from pathlib import Path
import sys
import numpy as np

sys.path.append(
    str(Path(__file__).resolve().parent.parent / "src")
)

from create_embeddings import create_embeddings


class TestEmbeddings(unittest.TestCase):

    def test_create_embeddings(self):

        chunks = [
            {
                "source": "sample.pdf",
                "text": "Python is easy to learn."
            },
            {
                "source": "sample.pdf",
                "text": "Machine learning uses data."
            }
        ]

        model, embeddings = create_embeddings(chunks)

        self.assertEqual(embeddings.shape[0], 2)
        self.assertEqual(embeddings.shape[1], 384)

        self.assertTrue(np.isfinite(embeddings).all())


if __name__ == "__main__":
    unittest.main()
