
import unittest
from unittest.mock import patch, MagicMock
from pathlib import Path
import sys

sys.path.append(
    str(Path(__file__).resolve().parent.parent / "src")
)

from generate_answer import generate_answer


class TestAnswerGeneration(unittest.TestCase):

    @patch("generate_answer.Groq")
    @patch.dict("os.environ", {"GROQ_API_KEY": "test_api_key"})
    def test_generate_answer(self, mock_groq):

        # Create a fake Groq response
        mock_client = MagicMock()
        mock_groq.return_value = mock_client

        mock_response = MagicMock()

        mock_response.choices[0].message.content = (
            "Python can be installed from its official website."
        )

        mock_client.chat.completions.create.return_value = (
            mock_response
        )

        # Sample question and retrieved context
        question = "How do I install Python?"

        context = (
            "Source: python_setup_guide.pdf\n"
            "Content: Download Python from the official website."
        )

        # Call the function
        answer = generate_answer(question, context)

        # Verify the answer
        self.assertEqual(
            answer,
            "Python can be installed from its official website."
        )

        # Verify Groq was called
        mock_client.chat.completions.create.assert_called_once()

    @patch("generate_answer.os.getenv", return_value=None)
    def test_missing_api_key(self, mock_getenv):

        # Verify missing API key raises ValueError
        with self.assertRaises(ValueError):
            generate_answer(
                "How do I install Python?",
                "Python installation information."
            )

        mock_getenv.assert_called_once_with("GROQ_API_KEY")

    @patch("generate_answer.Groq")
    @patch.dict("os.environ", {"GROQ_API_KEY": "test_api_key"})
    def test_empty_context(self, mock_groq):

        # Call function with empty context
        answer = generate_answer(
            "How do I install Python?",
            ""
        )

        # Verify fallback response
        self.assertEqual(
            answer,
            "Information not found in the available documents."
        )

        # Groq should not be called
        mock_groq.assert_not_called()


if __name__ == "__main__":
    unittest.main()
