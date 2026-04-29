function PostCard({ blog }){
    return(
        <div sytle={{
            border:"1px solid #ddd",
            margin:"20px",
            padding:"10px",
        }}>
            <h3>{blog.title}</h3>
            <p>{blog.content}</p>
            <button>Like</button>
            <button>comment</button>
        </div>
    );
}
export default PostCard