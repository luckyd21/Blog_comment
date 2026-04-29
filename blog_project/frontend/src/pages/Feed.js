import { useEffect,useState } from "react";
import API from "../api/axios";
import Navbar from "../components/Navbar";
import PostCard from "../components/PostCard";

function Feed(){
    const [blogs,setBlogs]=useState([]);
    useEffect(() =>{
        API.get("blog/")
        .then(res => setBlogs(res.data))
        .catch(err => console.log(err));

    }, []);
    return (
        <div>
            <Navbar />
            {blogs.map(blog => (
                <PostCard key = {blog.id} blog={blog} />
            ))}
        </div>
    );
}
export default Feed