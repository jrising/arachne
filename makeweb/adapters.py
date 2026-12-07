"""OpenAI adapters for the static-web authoring workbench."""

import asyncio
import base64
import io
import os

from dotenv import load_dotenv
from openai import OpenAI
from PIL import Image

from .providers import (
    CallbackProviders,
    GeneratedImage,
    GenerationRequest,
    VisualReview,
)


# GPT Image supports a limited set of native output dimensions.
NATIVE_SIZES = [(1024, 1024), (1536, 1024), (1024, 1536)]


def closest_native_size(width: int, height: int) -> tuple[int, int]:
    """Choose the native image size closest to the requested aspect ratio."""
    requested_ratio = width / height
    return min(
        NATIVE_SIZES,
        key=lambda size: abs((size[0] / size[1]) - requested_ratio),
    )


def generate_sync(request: GenerationRequest) -> GeneratedImage:
    load_dotenv()

    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY is not set.")

    native_width, native_height = closest_native_size(
        request.width, request.height
    )

    client = OpenAI()
    response = client.images.generate(
        model="gpt-image-2",
        prompt=request.prompt,
        size=f"{native_width}x{native_height}",
        quality="medium",
        n=1,
        output_format="png",
    )

    encoded = response.data[0].b64_json
    if not encoded:
        raise RuntimeError("OpenAI image response contained no b64_json data.")

    source = base64.b64decode(encoded)

    # Normalize to the workbench's requested *exact* dimensions.
    # This is center-crop + resize, preserving aspect ratio.
    with Image.open(io.BytesIO(source)) as image:
        image = image.convert("RGBA")
        source_ratio = image.width / image.height
        target_ratio = request.width / request.height

        if source_ratio > target_ratio:
            cropped_width = round(image.height * target_ratio)
            left = (image.width - cropped_width) // 2
            image = image.crop((left, 0, left + cropped_width, image.height))
        else:
            cropped_height = round(image.width / target_ratio)
            top = (image.height - cropped_height) // 2
            image = image.crop((0, top, image.width, top + cropped_height))

        image = image.resize(
            (request.width, request.height),
            Image.Resampling.LANCZOS,
        )
        output = io.BytesIO()
        image.save(output, format="PNG")

    return GeneratedImage(
        data=output.getvalue(),
        # Leave unknown rather than inventing an inaccurate price.
        # The workbench will retain the configured reservation.
        actual_cost_usd=None,
        notes=[
            f"OpenAI gpt-image-2 generated {native_width}x{native_height}.",
            f"Center-cropped and resized to {request.width}x{request.height}.",
            "Actual provider cost was not supplied; reservation retained.",
        ],
    )


async def generation_callback(request: GenerationRequest) -> GeneratedImage:
    # The OpenAI SDK is synchronous; avoid blocking Playwright's event loop.
    return await asyncio.to_thread(generate_sync, request)


async def review_not_implemented(*_args) -> VisualReview:
    raise RuntimeError("No visual-review adapter has been configured.")


def make_providers() -> CallbackProviders:
    """Factory used by --providers adapters:make_providers."""
    return CallbackProviders(generate=generation_callback)
