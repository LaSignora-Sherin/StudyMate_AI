
import unittest
from pathlib import Path
import sys

sys.path.append(
    str(Path(__file__).resolve().parent.parent / "src")
)

from extract_text import extract_documents
from chunk_text import create_chunks
from create_embeddings import create_embeddings
from build_faiss import build_faiss_index


class TestRAGPipeline(unittest.TestCase):

    def test_complete_pipeline(self):

        # Project paths
        base_dir = Path(__file__).resolve().parent.parent
        documents_dir = base_dir / "documents"

        # Step 1: Extract PDF text
        documents = extract_documents(documents_dir)

        self.assertIsInstance(documents, dict)
        self.assertGreater(len(documents), 0)

        # Step 2: Create text chunks
        all_chunks = create_chunks(documents)

        self.assertGreater(len(all_chunks), 0)

        # Step 3: Create embeddings
        model, embeddings = create_embeddings(all_chunks)

        self.assertEqual(
            embeddings.shape[0],
            len(all_chunks)
        )

        self.assertEqual(
            embeddings.shape[1],
            384
        )

        # Step 4: Build FAISS index
        index = build_faiss_index(embeddings)

        self.assertEqual(
            index.ntotal,
            len(all_chunks)
        )

        self.assertEqual(
            index.d,
            384
        )


if __name__ == "__main__":
    unittest.main()
