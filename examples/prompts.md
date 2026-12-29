# Example prompts

These show the kinds of questions GIS Pro is built for. They work the same way in Claude, Claude Code, Gemini and ChatGPT.

## ArcGIS Pro and ArcPy

- Write an ArcPy script that buffers every feature class in a file geodatabase by 100 meters and writes the results to a new geodatabase.
- My `arcpy.da.UpdateCursor` loop takes 40 minutes on 2 million rows. How can I make it faster?
- Which ArcGIS Pro geoprocessing tools replace the ArcMap tools in this old Python 2 script?

## QGIS and open source

- Show me how to reproject a folder of shapefiles to EPSG:3857 with GDAL's `ogr2ogr`, then the same in GeoPandas.
- How do I run a QGIS Processing algorithm from a standalone PyQGIS script?
- Convert this shapefile workflow to GeoParquet and explain what I gain.

## PostGIS and SQL

- Write a PostGIS query that finds every parcel within 500 feet of a river, using a spatial index.
- Why does `ST_Distance` give me degrees instead of meters, and how do I fix it?

## Spatial analysis concepts

- Explain the difference between a geographic and a projected coordinate system, with an example of when it matters.
- What interpolation method should I use for rainfall station data, and why?
- Walk me through a suitability analysis for siting a new fire station.
