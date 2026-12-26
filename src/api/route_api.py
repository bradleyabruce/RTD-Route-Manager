import utils.connection as connection
from classes.route import Route


#**************************************
# get_route_by_route_id()
#    - Returns Route object with all route information based on a given route_id.
#**************************************
def get_route_by_route_id(route_id):
    route_query = f"""
        SELECT 
            route_id,
            agency_id,
            route_short_name,
            route_long_name,
            route_desc,
            route_type,
            route_url,
            route_color,
            route_text_color
        FROM [ROUTES]
        WHERE route_id = '{route_id}'
        LIMIT 1
    """

    route = connection.query_into_single_object(route_query, Route)
    return route


#**************************************
# get_all_routes_for_stop_id()
#    - Returns array of Route objects with all route information that service a given stop_id.
#**************************************
def get_all_routes_for_stop_id(stop_id):
    all_routes_for_stop_id_query = f"""
        SELECT DISTINCT
            r.route_id,
            r.agency_id,
            r.route_short_name,
            r.route_long_name,
            r.route_desc,
            r.route_type,
            r.route_url,
            r.route_color,
            r.route_text_color
        FROM [ROUTES] r
        LEFT JOIN [TRIPS] t ON r.route_id = t.route_id
        LEFT JOIN [STOP_TIMES] st ON st.trip_id = t.trip_id
        WHERE stop_id = {stop_id}
        ORDER BY r.route_id
    """

    routes = connection.query_into_object_array(all_routes_for_stop_id_query, Route)
    return routes