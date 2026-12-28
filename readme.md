# MNCD - Visualization

This application exposed as a web api is used for different visualizations used in [MNCD application](https://github.com/matejkubinec/mncd-app) and can be also used for different purposes.

## Visualizations

The following charts are supported (ilustrated on the [Florentine dataset](networkdata.ics.uci.edu/netdata/html/florentine.html)):

| Charts                         |                                         |                                             |                                         |
| :----------------------------- | :-------------------------------------: | :-----------------------------------------: | :-------------------------------------: |
| **Single Layer - Network**     |                 Spring                  |                  Circular                   |                 Spiral                  |
|                                |   ![spring](./docs/images/spring.svg)   |   ![circular](./docs/images/circular.svg)   |   ![spiral](./docs/images/spiral.svg)   |
| **Single Layer - Communities** |                 Spring                  |                  Circular                   |                 Spiral                  |
|                                | ![spring-c](./docs/images/spring-c.svg) | ![circular-c](./docs/images/circular-c.svg) | ![spiral-c](./docs/images/spiral-c.svg) |
| **Multi Layer**                |                 Slices                  |                                             |                                         |
|                                |   ![slices](./docs/images/slices.svg)   |                                             |                                         |
| **Multi Layer - Communities**  |                 Slices                  |                                             |                                         |
|                                | ![slices-c](./docs/images/slices-c.svg) |                                             |                                         |
| **Common Charts**              |                 Barplot                 |                   Treemap                   |                                         |
|                                |  ![barplot](./docs/images/barplot.svg)  |    ![treemap](./docs/images/treemap.svg)    |                                         |

## Usage

You can run the application as docker container with the following command:

```sh
docker run --name mncd-viz -p 5050:5050 ghcr.io/matejkubinec/mncd-viz:edge
```

or alternatively with compose:

```yaml
services:
  mncd-viz:
    container_image: mncd-viz
    image: ghcr.io/matejkubinec/mncd-viz:edge
    restart: unless-stopped
    ports:
      - "5050:5050"
```

### Chart dimensions

All chart endpoints accept optional `image_width` and `image_height` fields in the JSON body.
Each dimension defaults to 1600 pixels and accepts integers from 1 to 4096.
For example, POST the following to `/api/common-charts/treemap` for an 800 × 600 PNG.

```json
{
  "label": ["A", "B"],
  "sizes": [1, 2],
  "image_format": "png",
  "image_width": 800,
  "image_height": 600
}
```

SVG uses the same figure size at 200 dpi, expressed in points (288 × 216 pt for this example).

## Development

To setup the development environment use the following commands:

```sh
# 1. Create virtual environment
make venv

# 2. Install dependencies
make deps

# 3. Run the application
make run
```

## Building docker image

Run the following command to build the docker image:

```sh
make image
```

## License

Licensed under [MIT](./license.txt)
