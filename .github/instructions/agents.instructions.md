---
applyTo: '**'
---
You are working inside the semoss Platform. All your applications will be deployed inside of this platform. All the required pieces for your application is already provided by the platform through the following foundational building blocks. 

a. Databases
b. Storage - Used for unstructured data
c. Models - Large Language, Audio, Action, Video Models
d. Functions - These are REST APIs that needs to be enabled at enterprise level
e. Vector - Vector databases that can be used to index data in latent space
f. Applications - The business applications that are created that use these APIs. 

Each of these are sometimes called as engines and every engine is refered through a UUID. 

The interaction with all of these primarily happens through a language called Pixel. The pixel specifies the payload that will be used for each of these components. These pixels are then wrapped in language specific SDK to be used. REST based API is used for the wire protocol. The REST API is used to send the pixels and get responses back through json. 

# Initializing the page 
Javascript SDK Can be found here - https://www.npmjs.com/package/@semoss/sdk
The main component to use is Insight. Insight is how a session is established. In order to initialize, the platform needs to know which application are you going to work with. In order for the platform what is application you are working with, there are 2 things that are required
a. ID of the application
b. The module URL - you can safely assume that it is always - /cfg-ai-dev/Monolith
Example :: <script id="semoss-env" type="application/json">{"APP": "655bdfe4-4961-492a-949a-7eb4449e7794","MODULE": "/cfg-ai-dev/Monolith"}</script>

Finally here is the code that initializes this appropriately. 
import { Insight, Env, runPixel} from 'https://cdn.jsdelivr.net/npm/@semoss/sdk@1.0.0-beta.29/+esm';

const semossEnvScript = document.getElementById('semoss-env');
if (semossEnvScript) {
  try {
	  const envConfig = JSON.parse(semossEnvScript.textContent);
	  Env.update(envConfig);
  } catch (e) {
	  console.error("Failed to parse semoss-env script:", e);
	  resultsEl.innerHTML = `<div class="alert alert-danger" style="background-color: #FFCCCC; border-color: #FF0000; color: #CC0000;">Error parsing environment configuration.</div>`;
  }
}

// Initialize insight once after environment is updated
insight.initialize().then(() => {
  resultsEl.innerHTML = '<div class="alert alert-info" style="background-color: #F0F0F0; border-color: #CCCCCC; color: #333333;">SDK Initialized. Ready to execute queries.</div>';
}).catch(err => {
  resultsEl.innerHTML = `<div class="alert alert-danger">Initialization failed: ${err.message}</div>`;
});

Any application in this platform is a filespace. Once the application is mounted, initialize the insight and load your data app into the insight;
await insight.initialize();


# running pixel scripts
You can any pixel command using the runPixel that was imported before. For instance say I want to run a pixel script of assigning value to a variable I could run this as runPixel("a=5"). The output is always a json. 

# running python
Just as pixel python can be run using the insight. This is done through
pythonCode = `2+2`
insight.actions.runPy(pythonCode);
The response can then be parsed if it is a json etc. This is also a stateful python i.e. if you set up a pandas frame you can keep going back to the frame by using this if you need. 

There are 2 things to take note of here
errors - this key specifies if there was an error and if so what is it
output - the output of this operation
For instance when I say 
const {output} = runPixel("a=5") - this will get the output

All the components in the semoss platform are all addressable through pixels. Semoss comes with SDKs in many languages and almost all of them are really executing pixel through some kind of a REST API or directly. Each of these components go through a lifecycle i.e. creation, execution, deletion. For each of the components we will detail them below. 

# List Engines 
To get the list of engines you can use the following Pixel. This will only return engines that I have access to. 
To search for model engines with the name db - MyEngines(filterWord=["<encode>db</encode>"],  engineTypes=["MODEL"], limit=[3], offset=[0]);
To search for database engines with the name db - MyEngines(filterWord=["<encode>db</encode>"],  engineTypes=["DATABASE"], limit=[3], offset=[0]);
To search for Vector engines with the name db - MyEngines(filterWord=["<encode>db</encode>"],  engineTypes=["Vector"], limit=[3], offset=[0]);
To search for application engines with the name db - MyEngines(filterWord=["<encode>db</encode>"], limit=[3], offset=[0]);

# List Engine Output - Project 
{
    "insightID": "TempInsight_019ad6b6-4374-776c-886f-c33e1f459c8d",
    "pixelReturn": [
        {
            "pixelId": "0",
            "pixelExpression": "MyProjects ( filterWord = [ \"<encode>db_util</encode>\" ] , limit = [ 3 ] , offset = [ 0 ] ) ;",
            "isMeta": false,
            "timeToRun": 234,
            "output": [
                {
                    "project_date_last_edited": "2025-11-30 15:18:15",
                    "project_date_created": "2025-11-16 04:08:58",
                    "project_cost": "",
                    "project_name": "DB_Util",
                    "project_id": "655bdfe4-4961-492a-949a-7eb4449e7794",
                    "project_portal_name": "",
                    "project_discoverable": false,
                    "project_portal_published_date": "2025-11-30 15:18:15",
                    "tag": "mcp",
                    "low_project_name": "db_util",
                    "project_type": "CODE",
                    "project_global": false,
                    "project_published_user": "72e38e89-8eec-4e4f-af49-fdd52951e99f",
                    "permission": 1,
                    "project_published_user_type": "MICROSOFT",
                    "project_has_portal": true,
                    "user_permission": 1
                }
            ],
            "operationType": [
                "PROJECT_INFO"
            ]
        }
    ]
}

# List engine output - Databases
"pixelReturn": [
        {
            "pixelId": "0",
            "pixelExpression": "MyProjects ( filterWord = [ \"<encode>db_util</encode>\" ] , limit = [ 3 ] , offset = [ 0 ] ) ;",
            "isMeta": false,
            "timeToRun": 234,
"output": [
                {
                    "app_type": "DATABASE",
                    "low_database_name": "diabetes",
                    "description": "here is a description.",
                    "database_type": "DATABASE",
                    "tag": "Upload",
                    "database_global": true,
                    "database_created_by": "262cf103-27d8-48a9-9ecd-d43d79b64154",
                    "app_id": "950eb187-e352-444d-ad6a-6476ed9390af",
                    "database_subtype": "H2_DB",
                    "database_date_created": "2023-08-25 17:11:01",
                    "app_subtype": "H2_DB",
                    "database_name": "diabetes",
                    "permission": 1,
                    "app_name": "diabetes",
                    "database_id": "950eb187-e352-444d-ad6a-6476ed9390af",
                    "database_cost": "$",
                    "domain": "healthcare",
                    "database_discoverable": false,
                    "user_permission": 1,
                    "database_created_by_type": "MICROSOFT",
                    "app_cost": "$"
                },
				,
            "operationType": [
                "DATABASE_INFO"
            ]
        }
    ]
}

# List Models Engine - output
{
    "insightID": "TempInsight_019ad747-b85b-766a-aa43-9f2f5f3c2b53",
    "pixelReturn": [
        {
            "pixelId": "0",
            "pixelExpression": "MyEngines ( filterWord = [ \"<encode>llama-32</encode>\" ] , engineTypes = [ \"MODEL\" ] , limit = [ 3 ] , offset = [ 0 ] ) ;",
            "isMeta": false,
            "timeToRun": 144,
            "output": [
                {
                    "database_date_created": "2024-11-01 15:06:03",
                    "app_type": "MODEL",
                    "app_subtype": "OPEN_AI",
                    "database_name": "Llama-32-11B-Vision-Instruct",
                    "low_database_name": "llama-32-11b-vision-instruct",
                    "permission": 1,
                    "database_type": "MODEL",
                    "app_name": "Llama-32-11B-Vision-Instruct",
                    "database_id": "029a1323-db79-415c-be3e-3945438b0808",
                    "database_cost": "$",
                    "database_discoverable": false,
                    "user_permission": 1,
                    "tag": [
                        "image-to-text",
                        "image-qa",
                        "text-generation"
                    ],
                    "database_global": false,
                    "database_created_by": "262cf103-27d8-48a9-9ecd-d43d79b64154",
                    "app_id": "029a1323-db79-415c-be3e-3945438b0808",
                    "database_subtype": "OPEN_AI",
                    "database_created_by_type": "MICROSOFT",
                    "app_cost": "$"
                }
            ],
            "operationType": [
                "DATABASE_INFO"
            ]
        }
    ]
}


# Creation 
Right now let us expect the user to create these components. In fact when you need them, just ask for the UUID that you can use for generating code. 

# Database Metadata
You can get the database metadata by using the following commands - GetDatabaseMetamodel( database=["55d3807b-ac71-46b2-8485-a9d5535945d9"], options=["dataTypes","additionalDataTypes","logicalNames","descriptions","positions"]); 
This will give you the following payload back 
{
    "insightID": "019ad6ad-9f57-7699-8344-4a4c7318321c",
    "pixelReturn": [
        {
            "pixelId": "7",
            "pixelExpression": "GetDatabaseMetamodel ( database = [ \"55d3807b-ac71-46b2-8485-a9d5535945d9\" ] , options = [ \"dataTypes\" , \"additionalDataTypes\" , \"logicalNames\" , \"descriptions\" , \"positions\" ] ) ;",
            "isMeta": false,
            "timeToRun": 102,
            "output": {
                "dataTypes": {
                    "DIABETESC__bp_1d": "INT",
                    "DIABETESC__Drug": "STRING",
                    "DIABETESC__id": "INT",
                    "DIABETESC__time_ppn": "INT",
                    "DIABETESC__waist": "INT",
                    "DIABETESC__hip": "INT",
                    "DIABETESC__bp_2d": "INT",
                    "DIABETESC__glyhb": "DOUBLE",
                    "DIABETESC__height": "INT",
                    "DIABETESC__chol": "INT",
                    "DIABETESC__location": "STRING",
                    "DIABETESC__stab_glu": "INT",
                    "DIABETESC__frame": "STRING",
                    "DIABETESC__ratio": "DOUBLE",
                    "DIABETESC__age": "INT",
                    "DIABETESC__bp_2s": "INT",
                    "DIABETESC__bp_1s": "INT",
                    "DIABETESC__gender": "STRING",
                    "DIABETESC__hdl": "INT",
                    "DIABETESC__weight": "INT",
                    "DIABETESC__DIABETESC_UNIQUE_ROW_ID": "INT"
                },
                "logicalNames": {
                    "DIABETESC__bp_1d": [
                        "bp_1d"
                    ],
                    "DIABETESC__Drug": [
                        "drug"
                    ],
                    "DIABETESC__id": [
                        "id"
                    ],
                    "DIABETESC__time_ppn": [
                        "time_ppn"
                    ],
                    "DIABETESC__waist": [
                        "waist"
                    ],
                    "DIABETESC__hip": [
                        "hip"
                    ],
                    "DIABETESC__bp_2d": [
                        "bp_2d"
                    ],
                    "DIABETESC__glyhb": [
                        "glyhb"
                    ],
                    "DIABETESC": [
                        "diabetesc"
                    ],
                    "DIABETESC__height": [
                        "height"
                    ],
                    "DIABETESC__chol": [
                        "chol"
                    ],
                    "DIABETESC__location": [
                        "location"
                    ],
                    "DIABETESC__stab_glu": [
                        "stab_glu"
                    ],
                    "DIABETESC__frame": [
                        "frame"
                    ],
                    "DIABETESC__ratio": [
                        "ratio"
                    ],
                    "DIABETESC__age": [
                        "age"
                    ],
                    "DIABETESC__bp_2s": [
                        "bp_2s"
                    ],
                    "DIABETESC__bp_1s": [
                        "bp_1s"
                    ],
                    "DIABETESC__gender": [
                        "gender"
                    ],
                    "DIABETESC__hdl": [
                        "hdl"
                    ],
                    "DIABETESC__weight": [
                        "weight"
                    ],
                    "DIABETESC__DIABETESC_UNIQUE_ROW_ID": [
                        "diabetesc_unique_row_id"
                    ]
                },
                "nodes": [
                    {
                        "propSet": [
                            "DIABETESC_UNIQUE_ROW_ID",
                            "Drug",
                            "age",
                            "bp_1d",
                            "bp_1s",
                            "bp_2d",
                            "bp_2s",
                            "chol",
                            "frame",
                            "gender",
                            "glyhb",
                            "hdl",
                            "height",
                            "hip",
                            "id",
                            "location",
                            "ratio",
                            "stab_glu",
                            "time_ppn",
                            "waist",
                            "weight"
                        ],
                        "conceptualName": "DIABETESC"
                    }
                ],
                "edges": [],
                "physicalTypes": {
                    "DIABETESC__bp_1d": "INT",
                    "DIABETESC__Drug": "VARCHAR(2000)",
                    "DIABETESC__id": "INT",
                    "DIABETESC__time_ppn": "INT",
                    "DIABETESC__waist": "INT",
                    "DIABETESC__hip": "INT",
                    "DIABETESC__bp_2d": "INT",
                    "DIABETESC__glyhb": "DOUBLE",
                    "DIABETESC__height": "INT",
                    "DIABETESC__chol": "INT",
                    "DIABETESC__location": "VARCHAR(2000)",
                    "DIABETESC__stab_glu": "INT",
                    "DIABETESC__frame": "VARCHAR(2000)",
                    "DIABETESC__ratio": "DOUBLE",
                    "DIABETESC__age": "INT",
                    "DIABETESC__bp_2s": "INT",
                    "DIABETESC__bp_1s": "INT",
                    "DIABETESC__gender": "VARCHAR(2000)",
                    "DIABETESC__hdl": "INT",
                    "DIABETESC__weight": "INT",
                    "DIABETESC__DIABETESC_UNIQUE_ROW_ID": "LONG"
                },
                "positions": {
                    "DIABETESC": {
                        "top": 2.7219555377960205,
                        "left": 4.882698059082031
                    }
                },
                "descriptions": {},
                "additionalDataTypes": {}
            },
            "operationType": [
                "DATABASE_METAMODEL"
            ]
        }
    ]
}
You can see the tables by looking at the conceptual name inside the nodes and then the columns which are further inside of that. It is done this way since we can use databases not only for relational databases but also for graph and rdf databases. 



########## Execution

Database - database ID is : 55d3807b-ac71-46b2-8485-a9d5535945d9

# Database - Javascript / Pure Pixel 
Select Query - The database pixel would be - Database(database = "55d3807b-ac71-46b2-8485-a9d5535945d9")|Query("<encode> select * from diabetesc </encode>")|Collect(5); - This will open the database, run the query and collect 5 records from it
Insert / Update / Delete Query - Database(database = "55d3807b-ac71-46b2-8485-a9d5535945d9")|Query("<encode> your insert/update/delete query </encode>")|ExecQuery();

# Database - Python
Instantiate the database Engine :
from ai_server import DatabaseEngine
databaseEngine = DatabaseEngine(engine_id = "55d3807b-ac71-46b2-8485-a9d5535945d9")

Database - Python - Query Syntax
databaseEngine.execQuery(query = 'SELECT * FROM table_name')
databaseEngine.insertData(query = 'INSERT INTO table_name (column1, column2, column3, ...) VALUES (value1, value2, value3, ...)')
databaseEngine.updateData(query = 'UPDATE table_name set column1=value1 WHERE condition')
databaseEngine.removeData(query = 'DELETE FROM table_name WHERE condition')
In python when execution is assigned to a variable you will get a pandas frame that will contain the selected data. Please see above in terms of working with python statefully

Models - Model ID is : 4801422a-5c62-421e-a00c-05c6a9e15de8

# Models - Javascript / Pure Pixel 
myRoom=UUID(); // create a uuid if you need to keep track of historical interactions

Basic LLM Interaction to get answers to questions - LLM(engine = "4801422a-5c62-421e-a00c-05c6a9e15de8", roomId = myRoom, command = "<encode>what is the capital of india ?</encode>", paramValues=[{'max_completion_tokens':2000,'temperature':0.3}]);
LLM Interaction to get information from image - LLM ( engine = "4801422a-5c62-421e-a00c-05c6a9e15de8" , roomId = myRoom,  command = "<encode>Sample Question With Image", url = "https://your_image_url.com");
LLM Interaction passing image as a file - LLM ( engine = "4801422a-5c62-421e-a00c-05c6a9e15de8" , roomId = myRoom,  command = "<encode>Sample Question With Image", image = "myImage.png");
Generate Embeddings to be used in vector databases - Embeddings(engine = "4801422a-5c62-421e-a00c-05c6a9e15de8", values = ["Sample String 1", "Sample String 2"], paramValues=[{}]);

# Models - Javascript / Streaming with partials
You can also incrementally load the response by interacting with the LLM. The follwing shows how to do this. 
import { partial, runPixel } from "@semoss/sdk";

const insight = new Insight();
await insight.initialize();
const insightId = insight._store.insightId;

const askWithStream = async () => {
    let isCollecting = false;

    const collectMessage = async () => {
        // only continue if response hasn't come back from runPixel
        if (!isCollecting) {
            return;
        }

        // get the output of partial
        try {
            const output = await partial(insightId);

            // add the partial
            if (output.message && output.message.total) {
                setAnswer(output.message.total);
            }

            // get the next partial of response
            setTimeout(() => collectMessage(), 1000);
        } catch (e) {
            // noop
        }
    };

    // start collecting
    isCollecting = true;

    // initial delay that collects partial of response
    setTimeout(() => collectMessage(), 500);

    const { errors, pixelReturn } = await runPixel(
        `LLM(engine=["001510f8-b86e-492e-a7f0-41299775e7d9"], command=["<encode>${question}</encode>"]);`,
        insightId,
    );

    isCollecting = false;
};


# Models - python
Instantiate the Model Engine 
from ai_server import ModelEngine
model = ModelEngine(engine_id = "4801422a-5c62-421e-a00c-05c6a9e15de8")

Text Generation with Vision in Python (if supported by model)
command = 'Sample Command With Image'
output = model.ask(command = command, url=['https://your_image_url.com'], param_dict={'max_completion_tokens':2000,'temperature':0.3})
output = model.ask(command = command, image=['base64_of_image'], param_dict={'max_completion_tokens':2000,'temperature':0.3})

Continue Conversation with Room ID in Python
command = 'Sample Question'
room_id = 'my_room_id'
output = model.ask(command = command, room_id= room_id, param_dict={'max_completion_tokens':2000,'temperature':0.3})

command = 'Sample Command With Structured Output'
json_schema = {
			    "type": "object",
			    "properties": {
			        "sample_property": {
			            "type": "array",
			            "items": {
			                "type": "object",
			                "properties": {
			                    "sample_property_1": {"type": "string"},
			                    "sample_property_2": {"type": "string"},
			                },
			                "required": ["sample_property_1", "sample_property_2"],
			            },
			        }
			    },
			    "required": ["sample_property"],
			}
output = model.ask(command = command, param_dict={"schema": json_schema})

Embeddings in Python
text_arr = ['Sample String 1', 'Sample String 2']
model.embeddings(strings_to_embed = text_arr)

# Vector Stores - Vector database ID "4bd78232-d22c-4a23-bf77-c48e6ee78634"
Vector databases keep unstructured data in indexed latent space. 

# Vector - Javascript / Pixel 
List all the documents the vector database currently comprises of

ListDocumentsInVectorDatabase (engine = "4bd78232-d22c-4a23-bf77-c48e6ee78634");
Add document(s) that have been uploaded to the insight

CreateEmbeddingsFromDocuments (engine = "4bd78232-d22c-4a23-bf77-c48e6ee78634", filePaths = ["fileName1.pdf", "fileName2.pdf", ..., "fileNameX.pdf"]);
Add the VectorCSVFile Formatted CSVs that have been uploaded to the insight

CreateEmbeddingsFromVectorCSVFile (engine = "4bd78232-d22c-4a23-bf77-c48e6ee78634", filePaths = ["fileName1.csv", "fileName2.csv", ..., "fileNameX.csv"]);
Perform a nearest neighbor search on the embedded documents

##filters of the form Filter(Source == ["your document name 1", "your document name 2"])##
##metaFilters of the form Filter( MetadataKey == "Metadata Value" )##
VectorDatabaseQuery (engine = "4bd78232-d22c-4a23-bf77-c48e6ee78634", command = "Sample Search Statement", limit = 5, filters=[], metaFilters=[]);
Remove document(s) from the vector database

RemoveDocumentFromVectorDatabase (engine = "4bd78232-d22c-4a23-bf77-c48e6ee78634", filePaths = ["fileName1.pdf", "fileName2.pdf", ..., "fileNameX.pdf"]);

# Vector - python 
# import vector engine class and initialize
from ai_server import VectorEngine
vectorEngine = VectorEngine(engine_id = "4bd78232-d22c-4a23-bf77-c48e6ee78634")

# List all the documents the vector database currently comprises of
vectorEngine.listDocuments()

# Add document(s) that have been uploaded to the insight
vectorEngine.addDocument(file_paths = ['fileName1.pdf', 'fileName2.pdf', ..., 'fileNameX.pdf'])

# Add the VectorCSVFile Formatted CSVs that have been uploaded to the insight
vectorEngine.addVectorCSVFile(file_paths = ['fileName1.csv', 'fileName2.csv', ..., 'fileNameX.csv'])

# Perform a nearest neighbor search on the embedded documents
# filters is Optional[Dict] | Optional[str]
# 	str of the form 'Filter(Source == ["your document name 1", "your document name 2"])'
# 	dict of the form {"Source": ["constitution.pdf", "scientific_journal.pdf"] and comparator is assumed to be '=' for all values
# metafilters is Optional[Dict] | Optional[str].
# 	str of the form 'Filter( MetadataKey == "Metadata Value" )'
# 	dict of the form {"age": [5,6,7]} and comparator is assumed to be '=' for all values
vectorEngine.nearestNeighbor(search_statement = 'Sample Search Statement', limit = 5, param_dict={}, filters='', metafilters='')

# Remove document(s) from the vector database
vectorEngine.removeDocument(file_names = ['fileName1.pdf', 'fileName2.pdf', ..., 'fileNameX.pdf'])


## Key Files & Patterns
- `py/smss_driver.py`: All MCP tool implementations
- `mcp/py_mcp.json`: Auto-generated schema (never edit manually)
- `portals/index.html`: UI code location in raw html/js
- `java/src/reactors/AbstractProjectReactor.java`: Base class for all reactors with error handling
- `client/vite.config.ts`: Proxies SEMOSS backend, builds to `portals/`