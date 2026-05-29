"""AI service for code analysis and semantic search."""

import json
import logging
from typing import Any, Dict, List, Optional

import httpx

from codesnippet_vault_pro.core.config import get_settings

logger = logging.getLogger(__name__)


class AIService:
    """AI service for code analysis using GLM-5.1."""

    def __init__(self):
        """Initialize AI service."""
        self.settings = get_settings()
        self.api_key = self.settings.GLM_API_KEY
        self.api_base = self.settings.GLM_API_BASE
        self.model = self.settings.GLM_MODEL
        self.enabled = self.settings.ENABLE_AI_FEATURES and bool(self.api_key)

    async def analyze_code(
        self,
        code: str,
        language: str,
    ) -> Dict[str, Any]:
        """Analyze code and generate tags, description, and embedding.

        Args:
            code: Code snippet to analyze
            language: Programming language

        Returns:
            Dictionary with tags, description, and embedding
        """
        if not self.enabled:
            return self._fallback_analysis(code, language)

        try:
            prompt = self._build_analysis_prompt(code, language)
            response = await self._call_glm_api(prompt)

            if response:
                return self._parse_analysis_response(response, code)
            else:
                return self._fallback_analysis(code, language)

        except Exception as e:
            logger.error(f"AI analysis failed: {e}")
            return self._fallback_analysis(code, language)

    async def generate_embedding(self, text: str) -> Optional[List[float]]:
        """Generate embedding for text.

        Args:
            text: Text to embed

        Returns:
            Embedding vector or None if failed
        """
        if not self.enabled:
            return None

        try:
            # Use GLM API for embedding generation
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            }

            payload = {
                "model": self.model,
                "input": text[:2000],  # Limit input size
            }

            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.api_base}/embeddings",
                    headers=headers,
                    json=payload,
                    timeout=30.0,
                )

                if response.status_code == 200:
                    data = response.json()
                    return data.get("data", [{}])[0].get("embedding")
                else:
                    logger.warning(f"Embedding API returned {response.status_code}")
                    return None

        except Exception as e:
            logger.error(f"Embedding generation failed: {e}")
            return None

    async def semantic_search(
        self,
        query: str,
        snippets: List[Dict[str, Any]],
        threshold: float = 0.7,
    ) -> List[Dict[str, Any]]:
        """Perform semantic search on snippets.

        Args:
            query: Search query
            snippets: List of snippet dictionaries
            threshold: Similarity threshold

        Returns:
            Ranked list of snippets with similarity scores
        """
        if not self.enabled or not snippets:
            return snippets

        try:
            query_embedding = await self.generate_embedding(query)
            if not query_embedding:
                return snippets

            # Calculate cosine similarity
            results = []
            for snippet in snippets:
                snippet_embedding = snippet.get("embedding")
                if snippet_embedding:
                    similarity = self._cosine_similarity(
                        query_embedding,
                        snippet_embedding,
                    )
                    if similarity >= threshold:
                        snippet["similarity_score"] = similarity
                        results.append(snippet)
                else:
                    results.append(snippet)

            # Sort by similarity score
            results.sort(
                key=lambda x: x.get("similarity_score", 0),
                reverse=True,
            )
            return results

        except Exception as e:
            logger.error(f"Semantic search failed: {e}")
            return snippets

    async def suggest_tags(
        self,
        code: str,
        language: str,
        existing_tags: List[str],
    ) -> List[str]:
        """Suggest tags for a code snippet.

        Args:
            code: Code snippet
            language: Programming language
            existing_tags: Existing tags to avoid duplicates

        Returns:
            List of suggested tags
        """
        if not self.enabled:
            return self._extract_tags_from_code(code, language)

        try:
            prompt = f"""Analyze this {language} code and suggest 3-5 relevant tags.
            Existing tags to avoid: {', '.join(existing_tags) if existing_tags else 'None'}

            Code:
            ```{language}
            {code[:2000]}
            ```

            Return only a JSON array of tag strings, e.g., ["tag1", "tag2", "tag3"]
            """

            response = await self._call_glm_api(prompt)
            if response:
                try:
                    tags = json.loads(response)
                    if isinstance(tags, list):
                        return [t for t in tags if isinstance(t, str)][:5]
                except json.JSONDecodeError:
                    pass

            return self._extract_tags_from_code(code, language)

        except Exception as e:
            logger.error(f"Tag suggestion failed: {e}")
            return self._extract_tags_from_code(code, language)

    async def _call_glm_api(self, prompt: str) -> Optional[str]:
        """Call GLM API with prompt.

        Args:
            prompt: Prompt to send

        Returns:
            API response content or None
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            "temperature": 0.3,
        }

        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.api_base}/chat/completions",
                headers=headers,
                json=payload,
                timeout=60.0,
            )

            if response.status_code == 200:
                data = response.json()
                return data.get("choices", [{}])[0].get("message", {}).get("content")
            else:
                logger.warning(f"GLM API returned {response.status_code}")
                return None

    def _build_analysis_prompt(self, code: str, language: str) -> str:
        """Build analysis prompt for code.

        Args:
            code: Code to analyze
            language: Programming language

        Returns:
            Formatted prompt
        """
        return f"""Analyze this {language} code snippet and provide:
1. A brief description (max 100 words)
2. 3-5 relevant tags
3. Key functionality summary

Code:
```
{code[:3000]}
```

Return a JSON object with this structure:
{{
    "description": "brief description",
    "tags": ["tag1", "tag2", "tag3"],
    "summary": "key functionality"
}}
"""

    def _parse_analysis_response(
        self,
        response: str,
        code: str,
    ) -> Dict[str, Any]:
        """Parse AI analysis response.

        Args:
            response: API response
            code: Original code

        Returns:
            Parsed analysis dictionary
        """
        try:
            # Extract JSON from response
            json_str = response
            if "```json" in response:
                json_str = response.split("```json")[1].split("```")[0]
            elif "```" in response:
                json_str = response.split("```")[1].split("```")[0]

            data = json.loads(json_str.strip())

            return {
                "description": data.get("description", ""),
                "tags": data.get("tags", []),
                "summary": data.get("summary", ""),
                "embedding": None,  # Generated separately
            }

        except (json.JSONDecodeError, IndexError) as e:
            logger.warning(f"Failed to parse AI response: {e}")
            return self._fallback_analysis(code, "unknown")

    def _fallback_analysis(
        self,
        code: str,
        language: str,
    ) -> Dict[str, Any]:
        """Fallback analysis when AI is unavailable.

        Args:
            code: Code snippet
            language: Programming language

        Returns:
            Basic analysis dictionary
        """
        tags = self._extract_tags_from_code(code, language)

        # Generate simple description
        lines = code.strip().split("\n")
        first_line = lines[0] if lines else ""

        description = f"A {language} code snippet"
        if len(lines) > 1:
            description += f" with {len(lines)} lines"

        return {
            "description": description,
            "tags": tags,
            "summary": first_line[:100],
            "embedding": None,
        }

    def _extract_tags_from_code(
        self,
        code: str,
        language: str,
    ) -> List[str]:
        """Extract tags from code using simple heuristics.

        Args:
            code: Code snippet
            language: Programming language

        Returns:
            List of extracted tags
        """
        tags = [language.lower()]

        # Language-specific patterns
        patterns = {
            "python": ["def", "class", "import", "async", "lambda"],
            "javascript": ["function", "const", "let", "async", "await", "=>"],
            "typescript": ["interface", "type", "class", "async", "await"],
            "java": ["public", "class", "interface", "static"],
            "go": ["func", "struct", "interface", "goroutine"],
            "rust": ["fn", "struct", "impl", "trait"],
        }

        code_lower = code.lower()
        lang_patterns = patterns.get(language.lower(), [])

        for pattern in lang_patterns:
            if pattern in code_lower:
                if pattern == "async" or pattern == "await":
                    tags.append("async")
                elif pattern == "def" or pattern == "fn" or pattern == "func":
                    tags.append("function")
                elif pattern == "class" or pattern == "struct":
                    tags.append("class")
                elif pattern == "interface" or pattern == "trait":
                    tags.append("interface")

        # Remove duplicates and limit
        tags = list(dict.fromkeys(tags))[:5]
        return tags

    def _cosine_similarity(
        self,
        vec1: List[float],
        vec2: List[float],
    ) -> float:
        """Calculate cosine similarity between two vectors.

        Args:
            vec1: First vector
            vec2: Second vector

        Returns:
            Cosine similarity score
        """
        if len(vec1) != len(vec2):
            return 0.0

        dot_product = sum(a * b for a, b in zip(vec1, vec2))
        norm1 = sum(a * a for a in vec1) ** 0.5
        norm2 = sum(b * b for b in vec2) ** 0.5

        if norm1 == 0 or norm2 == 0:
            return 0.0

        return dot_product / (norm1 * norm2)


# Global AI service instance
ai_service = AIService()
