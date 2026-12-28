from enum import Enum
import math
from typing import List, NamedTuple
from pydantic import BaseModel, Field, field_validator, ValidationInfo, model_validator
from fastapi import Response, status
from matplotlib.figure import Figure
from app import constants, figure


class ImageFormat(str, Enum):
    svg = "svg"
    png = "png"


class Layout(str, Enum):
    spring = "spring"
    circular = "circular"
    spiral = "spiral"


class Actor(NamedTuple):
    index: int
    name: str


class Layer(NamedTuple):
    index: int
    name: str


class Edge(NamedTuple):
    actor_from: int
    layer_from: int
    actor_to: int
    layer_to: int
    weight: int

    def to_list(self):
        return [
            self.actor_from,
            self.layer_from,
            self.actor_to,
            self.layer_to,
            self.weight,
        ]


class ActorToCommunity(NamedTuple):
    actor: int
    community: int


class Community(NamedTuple):
    index: int
    name: str


class FigureResponse(Response):
    def __init__(self, fig: Figure, format: ImageFormat):
        if format == ImageFormat.svg:
            content = figure.to_svg(fig)
            super().__init__(content, media_type="image/svg+xml")
        else:
            content = figure.to_png(fig)
            super().__init__(content, media_type="image/png")


class ChartBody(BaseModel):
    image_format: ImageFormat = ImageFormat.svg
    image_width: int = Field(
        default=constants.figsize[0] * constants.dpi, ge=1, le=4096, description="Width in pixels"
    )
    image_height: int = Field(
        default=constants.figsize[1] * constants.dpi, ge=1, le=4096, description="Height in pixels"
    )

    def render(self, fig: Figure) -> FigureResponse:
        def inches(pixels: int) -> float:
            size = pixels / constants.dpi
            # Agg truncates fractional pixels, e.g. 402 / 200 * 200 is just below 402.
            if size * constants.dpi < pixels:
                return math.nextafter(size, math.inf)
            return size

        fig.set_size_inches(inches(self.image_width), inches(self.image_height))
        return FigureResponse(fig, self.image_format)


class BarplotBody(ChartBody):
    x: List[int]
    xlabel: str
    y: List[int]
    ylabel: str
    labels: List[str]

    @model_validator(mode="after")
    def verify_lengths(self):
        if len(self.y) != len(self.x):
            raise ValueError("length of 'y' must match length of 'x'")

        if len(self.x) != len(self.labels):
            raise ValueError("length of 'labels' must match length of 'x'")

        return self


class TreemapBody(ChartBody):
    label: List[str]
    sizes: List[int]

    @model_validator(mode="after")
    def verify_lengths(self):
        if len(self.sizes) != len(self.label):
            raise ValueError("sizes length must match label length")
        return self

    @field_validator("sizes")
    def validate_sizes_total(cls, sizes: List[int], info: ValidationInfo):
        if sum(sizes) == 0:
            raise ValueError("sum of sizes must be greater than zero")
        return sizes


class SingleLayerNetworkBody(ChartBody):
    layout: Layout = Layout.circular
    edge_list: str


class SingleLayerCommunityBody(ChartBody):
    layout: Layout = Layout.circular
    edge_list: str
    community_list: str


class MultiLayerSlicesBody(ChartBody):
    edge_list: str


class MultiLayerCommunitySlicesBody(ChartBody):
    edge_list: str
    community_list: str


class NotImplementedResponse(Response):
    def __init__(self, message: str):
        super().__init__(
            status_code=status.HTTP_501_NOT_IMPLEMENTED,
            content=message,
        )
