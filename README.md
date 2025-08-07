# Spark Analysis and Testing Learning Project

## Project Structure

- `notebooks/` - Interactive Jupyter notebooks for learning
  - `spark_analysis.ipynb` - Spark analysis examples
  - `bucket-joins-in-iceberg.ipynb` - Iceberg bucket join demonstrations
  - `Caching.ipynb` - Spark caching and persistence
  - `DatasetApi.ipynb` - Working with Spark Dataset API
- `src/` - Source code and utilities
- `data/` - Data files for exercises
- `warehouse/` - Iceberg warehouse storage location
- `artifacts/` - Generated artifacts and outputs


## Running the Environment
1. Install the required dependencies in `requirements.txt`
run `pip install -r requirements.txt` 

2. Setup Spark Locally 

3. Start the complete environment using Docker:
   `docker compose up`

4. Use `python -m pytest` to run Chispa tests

5. Access the services:
   - Jupyter Notebook: `http://localhost:8888`
   - Spark UI: `http://localhost:8080`
   - MinIO Console: `http://localhost:9001`
   - Iceberg REST Catalog: `http://localhost:8181`

## Testing Framework

The project uses Chispa, a testing library specifically designed for PySpark DataFrame comparisons, along with pytest. The test suite includes:

### Test Structure
- `src/tests/conftest.py`: Sets up a local Spark session for testing using pytest fixtures
- All tests use the shared Spark session for consistent testing environment

### Key Test Cases

1. **Monthly User Site Hits (test_monthly_user_site_hits.py)**
   - Tests aggregation of user site hits on a monthly basis, handling edge cases like empty hit arrays and multiple partitions

2. **Player Slowly Changing Dimension (test_player_scd.py)**
   - Tests SCD logic for tracking player data changes over time, validating tracking of player scores classes across seasons and handles multiplerecords and class changes for players

3. **Team Vertex Transformation (test_team_vertex_job.py)**
   - Tests team data transformation for graph database structure, validating handling of team properties inside nested data
  

## Infrastructure Components

The project includes:
- Apache Spark with Iceberg integration
- MinIO object storage (S3-compatible)
- Iceberg REST catalog service
- Jupyter notebook environment


## Notebooks 

1. Start with the basic Spark concepts in `spark_analysis.ipynb`
2. Explore data caching and persistence in `Caching.ipynb`
3. Learn about the Dataset API in `DatasetApi.ipynb`
4. Advanced topics with Iceberg in `bucket-joins-in-iceberg.ipynb`








