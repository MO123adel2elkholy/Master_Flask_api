# Flask 
## Flask is mimimal WEB for Developing WEb apps 
* Running Command  flask --app app run
* Congigure Ruff (liniting and formating tool ) for your code 
'''
{
  "[python]": {
    "editor.formatOnSave": true,
    "editor.defaultFormatter": "charliermarsh.ruff"
  }
}
''''
* Our Flask Prject Structure Ecommerce/apps/app1/app2
* we created our like that for modularity and Scalabilty 
* In __init__.py file create_app  works ass Factory Function (design pattern) for creating Flask app 
* this Enaples us from single Concern of responsabilty (Diffrent configuration for Diffrent APPs , Production and Development Stages  )
* enaples us For isolation of code Base From Businnes Logic 
# What is Alembic 
* alembic is Database migration too that Enaples us to migration on Flask Ddatabase models through Flask-Migrate 

# what is Flask blue Print 

 * blueprint makes our app more modular and easy to manitains and sacaling 


# What is Marshmallow 
* Marshmallow is Python  Packe for Data serealization bulit on flask


# what is apifairy 
* apifairy is minimal framework buit on flask to Enaples Rest opertions in easy way unlike marshmallow  which we do this in complicated way 

## Database Desingn Schema 
this is the database for this project 

(Ecommerce/docs/DatabaseSchema.jpg)[Database]!